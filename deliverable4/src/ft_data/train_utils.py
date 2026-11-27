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


def modelfile_for(base_modelfile: str, from_path: str) -> str:
    """Modelfile del modelo afinado: misma TEMPLATE y PARSER que la base, temperature 0."""
    tmpl = re.search(r'^TEMPLATE """.*?"""', base_modelfile, flags=re.S | re.M)
    parser = re.search(r'^PARSER .*$', base_modelfile, flags=re.M)
    if tmpl is None:
        raise ValueError('el Modelfile base no tiene TEMPLATE')
    lines = [f'FROM {from_path}', tmpl.group(0)]
    if parser:
        lines.append(parser.group(0))
    lines.append('PARAMETER temperature 0')
    return '\n'.join(lines) + '\n'
