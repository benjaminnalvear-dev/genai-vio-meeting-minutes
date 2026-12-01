"""Publica en Hugging Face el adapter LoRA, los GGUF q4_K_M que produjeron los resultados y su evidencia.

Uso (en Colab, con el secreto HF_TOKEN):
  python train/publish_hf.py --repo <usuario>/ministral-3-3b-actas-decisiones
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--repo', required=True)
    ap.add_argument('--train-run', type=Path, default=ROOT / 'runs' / 'train')
    ap.add_argument('--export', type=Path, default=ROOT / 'runs' / 'export')
    ap.add_argument('--private', action='store_true')
    a = ap.parse_args(argv)
    from huggingface_hub import HfApi
    api = HfApi(token=os.environ.get('HF_TOKEN'))
    api.create_repo(a.repo, repo_type='model', private=a.private, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        shutil.copytree(a.train_run / 'adapter', t / 'adapter')
        shutil.copytree(a.export / 'gguf', t / 'gguf')
        ev = t / 'evidence'
        ev.mkdir()
        for src in [a.train_run / 'log_history.json', a.train_run / 'train_meta.json',
                    a.train_run / 'loss_curves.png', a.export / 'export_meta.json',
                    ROOT / 'train' / 'config.json', ROOT / 'data' / 'build' / 'stats.json',
                    ROOT / 'data' / 'build' / 'separation.json']:
            if src.exists():
                shutil.copy(src, ev / src.name)
        card = (ROOT / 'train' / 'MODEL_CARD.md').read_text(encoding='utf-8')
        meta = json.loads((a.train_run / 'train_meta.json').read_text(encoding='utf-8'))
        exp = json.loads((a.export / 'export_meta.json').read_text(encoding='utf-8'))
        card = (card.replace('{{REPO}}', a.repo)
                    .replace('{{TRAIN_SECONDS}}', str(meta['train_seconds']))
                    .replace('{{GPU}}', meta['gpu'])
                    .replace('{{STEPS}}', str(meta['optimizer_steps']))
                    .replace('{{TRAIN_EXAMPLES}}', str(meta['data']['train_examples']))
                    .replace('{{EVAL_EXAMPLES}}', str(meta['data']['eval_examples']))
                    .replace('{{GGUF}}', exp['gguf'][0]['file'])
                    .replace('{{GGUF_SHA}}', exp['gguf'][0]['sha256']))
        (t / 'README.md').write_text(card, encoding='utf-8')
        api.upload_folder(repo_id=a.repo, folder_path=str(t), repo_type='model',
                          commit_message='Entregable 4: adapter LoRA + GGUF q4_K_M del Agente de Decisiones')
    print(f'https://huggingface.co/{a.repo}')


if __name__ == '__main__':
    main()
