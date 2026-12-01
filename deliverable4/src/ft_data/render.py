"""Texto de entrenamiento idéntico a la plantilla de Ollama para ministral-3:3b.

Plantilla (`ollama show --modelfile ministral-3:3b`), con system propio:
  [SYSTEM_PROMPT]{system}[/SYSTEM_PROMPT][INST]{user}[/INST]{assistant}</s>[INST]...
El tokenizador agrega <s> al inicio. Solo los turnos del asistente (con su </s>) llevan loss.
"""
from __future__ import annotations

BOS, EOS = '<s>', '</s>'


def render_ollama(messages: list[dict]) -> list[tuple[str, bool]]:
    segs: list[tuple[str, bool]] = [(BOS, False)]
    for m in messages:
        role, content = m['role'], m['content']
        if role == 'system':
            segs.append((f'[SYSTEM_PROMPT]{content}[/SYSTEM_PROMPT]', False))
        elif role == 'user':
            segs.append((f'[INST]{content}[/INST]', False))
        elif role == 'assistant':
            segs.append((content + EOS, True))
        else:
            raise ValueError(f'rol no soportado: {role}')
    return segs
