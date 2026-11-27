"""QLoRA del Agente de Decisiones sobre Ministral 3B (Entregable 4).

Uso (desde deliverable4/, con GPU):
  python train/train_decisions_lora.py --data data/build --config train/config.json --out runs/train
Sin GPU:
  --dry-run        tokeniza, filtra por largo e imprime estadísticas
  --check-tokens   compara el conteo de tokens del prompt con prompt_eval_count de Ollama
"""
from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'src'), str(ROOT.parent / 'deliverable3' / 'src')]

from ft_data.build import filter_by_length  # noqa: E402
from ft_data.render import render_ollama  # noqa: E402
from ft_data.train_utils import IGNORE, encode_segments  # noqa: E402


def load_rows(path: Path) -> list[dict]:
    return [json.loads(l) for l in Path(path).read_text(encoding='utf-8').splitlines() if l.strip()]


def tokenized(rows, tok):
    def encode(s):
        return tok(s, add_special_tokens=False)['input_ids']
    return [{'id': r['id'], **encode_segments(render_ollama(r['messages']), encode)} for r in rows]


def check_tokens(rows, tok, host: str, model: str, n: int = 3) -> list[dict]:
    """Tokens del prompt (system + user) según nuestro renderizado vs. los que cuenta Ollama."""
    import requests
    out = []
    for r in rows[:n]:
        msgs = r['messages'][:2]
        ours = sum(len(tok(t, add_special_tokens=False)['input_ids']) for t, _ in render_ollama(msgs))
        res = requests.post(f'{host}/api/chat', json={'model': model, 'messages': msgs, 'stream': False,
                                                      'options': {'num_predict': 1, 'temperature': 0,
                                                                  'num_ctx': 12288}}, timeout=900).json()
        out.append({'id': r['id'], 'ours': ours, 'ollama': res.get('prompt_eval_count')})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--data', type=Path, default=ROOT / 'data' / 'build')
    ap.add_argument('--config', type=Path, default=ROOT / 'train' / 'config.json')
    ap.add_argument('--out', type=Path, default=ROOT / 'runs' / 'train')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--check-tokens', action='store_true')
    ap.add_argument('--ollama-host', default='http://127.0.0.1:11434')
    ap.add_argument('--ollama-model', default=None, help='modelo base en Ollama para --check-tokens')
    a = ap.parse_args(argv)
    cfg = json.loads(a.config.read_text(encoding='utf-8'))

    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(cfg['base_model'], fix_mistral_regex=True)
    train_rows, eval_rows = load_rows(a.data / 'train.jsonl'), load_rows(a.data / 'eval.jsonl')
    if a.check_tokens:
        res = check_tokens(eval_rows, tok, a.ollama_host, a.ollama_model or cfg['ollama_base'])
        # Diagnóstico: con texto plano Ollama cuenta exactamente +1 token (plantilla correcta); con
        # dígitos y puntuación su motor parte más fino que el tokenizador oficial (tekken/mistral-common),
        # que es el que usamos para entrenar. La diferencia afecta igual a la base y al afinado.
        for r in res:
            r['ratio'] = round(r['ollama'] / r['ours'], 3) if r['ollama'] else None
        print(json.dumps(res, indent=1))
        return

    train, dropped_t = filter_by_length(tokenized(train_rows, tok), lambda e: len(e['input_ids']), cfg['max_len'])
    evals, dropped_e = filter_by_length(tokenized(eval_rows, tok), lambda e: len(e['input_ids']), cfg['max_len'])
    lens = sorted(len(e['input_ids']) for e in train)
    data_stats = {'train_examples': len(train), 'eval_examples': len(evals),
                  'dropped_overlong': dropped_t + dropped_e,
                  'tokens_per_example': {'min': lens[0], 'median': lens[len(lens) // 2], 'max': lens[-1]},
                  'loss_tokens': sum(sum(l != IGNORE for l in e['labels']) for e in train)}
    print(json.dumps(data_stats, indent=1))
    if a.dry_run:
        return

    import peft
    import torch
    import transformers
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
    from transformers import (AutoModelForImageTextToText, BitsAndBytesConfig, Trainer,
                              TrainingArguments, set_seed)
    set_seed(cfg['seed'])
    q = cfg['quantization']
    model = AutoModelForImageTextToText.from_pretrained(
        cfg['base_model'], dtype=torch.float16, device_map={'': 0},
        quantization_config=BitsAndBytesConfig(
            load_in_4bit=q['load_in_4bit'], bnb_4bit_quant_type=q['bnb_4bit_quant_type'],
            bnb_4bit_use_double_quant=q['bnb_4bit_use_double_quant'], bnb_4bit_compute_dtype=torch.float16))
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=cfg['gradient_checkpointing'],
                                            gradient_checkpointing_kwargs={'use_reentrant': False})
    lc = cfg['lora']
    model = get_peft_model(model, LoraConfig(r=lc['r'], lora_alpha=lc['alpha'], lora_dropout=lc['dropout'],
                                             target_modules=lc['target_modules'], task_type='CAUSAL_LM'))
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)

    def collate(batch):
        e = batch[0]
        ids = torch.tensor([e['input_ids']])
        return {'input_ids': ids, 'attention_mask': torch.ones_like(ids), 'labels': torch.tensor([e['labels']])}

    steps_per_epoch = max(1, len(train) // cfg['grad_accum'])
    args = TrainingArguments(
        output_dir=str(a.out / 'checkpoints'), per_device_train_batch_size=cfg['batch_size'],
        per_device_eval_batch_size=1, gradient_accumulation_steps=cfg['grad_accum'],
        num_train_epochs=cfg['epochs'], learning_rate=cfg['learning_rate'], lr_scheduler_type=cfg['lr_scheduler'],
        warmup_ratio=cfg['warmup_ratio'], optim=cfg['optim'], fp16=cfg['fp16'], logging_steps=1,
        eval_strategy='steps', eval_steps=max(1, steps_per_epoch // 2), save_strategy='no',
        report_to=[], seed=cfg['seed'], remove_unused_columns=False, dataloader_pin_memory=False)
    trainer = Trainer(model=model, args=args, train_dataset=train, eval_dataset=evals, data_collator=collate)
    t0 = time.time()
    trainer.train()
    seconds = round(time.time() - t0, 1)
    a.out.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(a.out / 'adapter')
    tok.save_pretrained(a.out / 'adapter')
    (a.out / 'log_history.json').write_text(json.dumps(trainer.state.log_history, indent=1), encoding='utf-8')
    meta = {'config': cfg, 'data': data_stats, 'trainable_params': trainable, 'train_seconds': seconds,
            'gpu': torch.cuda.get_device_name(0), 'python': platform.python_version(),
            'optimizer_steps': trainer.state.global_step,
            'versions': {'torch': torch.__version__, 'transformers': transformers.__version__,
                         'peft': peft.__version__}}
    (a.out / 'train_meta.json').write_text(json.dumps(meta, indent=1), encoding='utf-8')
    print(json.dumps({k: meta[k] for k in ('train_seconds', 'gpu', 'optimizer_steps', 'trainable_params')}, indent=1))


if __name__ == '__main__':
    main()
