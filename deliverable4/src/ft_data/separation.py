"""Separación entre reuniones de entrenamiento y de evaluación (IDs y 8-gramas compartidos)."""
from __future__ import annotations

import re
import unicodedata


def _tokens(tr: dict) -> list[str]:
    text = ' '.join(u['text'] for u in tr['utterances'])
    text = unicodedata.normalize('NFKD', text.lower())
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return re.findall(r'[a-z0-9]+', text)


def _ngrams(tr: dict, n: int) -> set[tuple]:
    t = _tokens(tr)
    return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}


def separation_report(train_trs: dict, eval_trs: dict, n: int = 8) -> dict:
    """max_ngram_overlap: máxima fracción de n-gramas de una reunión de entrenamiento que
    aparecen en una reunión de evaluación."""
    ev = {mid: _ngrams(tr, n) for mid, tr in eval_trs.items()}
    best, pair = 0.0, None
    for mid, tr in train_trs.items():
        grams = _ngrams(tr, n)
        if not grams:
            continue
        for eid, eg in ev.items():
            frac = len(grams & eg) / len(grams)
            if frac > best:
                best, pair = frac, [mid, eid]
    return {'n': n, 'train_meetings': len(train_trs), 'eval_meetings': len(eval_trs),
            'shared_ids': sorted(set(train_trs) & set(eval_trs)),
            'max_ngram_overlap': round(best, 4), 'worst_pair': pair}


def overlapping_ids(trs: dict, others: dict, threshold: float = 0.05, n: int = 8) -> list[str]:
    """Reuniones de `trs` que comparten más de `threshold` de sus n-gramas con alguna de `others`."""
    oth = [_ngrams(tr, n) for tr in others.values()]
    out = []
    for mid in sorted(trs):
        grams = _ngrams(trs[mid], n)
        if grams and any(len(grams & o) / len(grams) > threshold for o in oth):
            out.append(mid)
    return out
