"""Piezas puras del entrenamiento y la exportación (se prueban sin GPU)."""
from __future__ import annotations

import re
from typing import Callable

IGNORE = -100  # etiqueta que la loss de transformers ignora


def encode_segments(segs: list[tuple[str, bool]], encode: Callable[[str], list[int]]) -> dict:
    """Tokeniza segmento por segmento (así la máscara coincide con el texto) y pone IGNORE en
    todo lo que no es respuesta del asistente."""
    ids, labels = [], []
    for text, loss in segs:
        t = encode(text)
        ids += t
        labels += t if loss else [IGNORE] * len(t)
    return {'input_ids': ids, 'labels': labels}


def modelfile_for(base_modelfile: str, from_path: str | list[str]) -> str:
    """Modelfile del modelo afinado: misma TEMPLATE y PARSER que la base, temperature 0.
    `from_path` puede ser varios archivos (GGUF de texto + proyector de visión de la base)."""
    tmpl = re.search(r'^TEMPLATE """.*?"""', base_modelfile, flags=re.S | re.M)
    parser = re.search(r'^PARSER .*$', base_modelfile, flags=re.M)
    if tmpl is None:
        raise ValueError('el Modelfile base no tiene TEMPLATE')
    paths = [from_path] if isinstance(from_path, str) else list(from_path)
    lines = [f'FROM {p}' for p in paths] + [tmpl.group(0)]
    if parser:
        lines.append(parser.group(0))
    lines.append('PARAMETER temperature 0')
    return '\n'.join(lines) + '\n'


def training_kwargs(cfg: dict, out_dir: str, n_train: int) -> dict:
    """Argumentos de transformers.TrainingArguments (5.x: warmup_ratio ya no existe; warmup_steps
    acepta un float en [0, 1) como proporción de los pasos totales)."""
    steps_per_epoch = max(1, n_train // cfg['grad_accum'])
    return dict(output_dir=out_dir, per_device_train_batch_size=cfg['batch_size'], per_device_eval_batch_size=1,
                gradient_accumulation_steps=cfg['grad_accum'], num_train_epochs=cfg['epochs'],
                learning_rate=cfg['learning_rate'], lr_scheduler_type=cfg['lr_scheduler'],
                warmup_steps=cfg['warmup_ratio'], optim=cfg['optim'], fp16=cfg['fp16'], logging_steps=1,
                eval_strategy='steps', eval_steps=max(1, steps_per_epoch // 2), save_strategy='no',
                report_to=[], seed=cfg['seed'], remove_unused_columns=False, dataloader_pin_memory=False)
