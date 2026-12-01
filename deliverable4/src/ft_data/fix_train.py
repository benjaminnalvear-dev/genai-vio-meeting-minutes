"""Rúbricas de train llevadas a la convención de test (la que usan los prompts v2/v3)."""
from __future__ import annotations

import copy
import unicodedata


def _norm(s: str) -> str:
    s = unicodedata.normalize('NFKD', str(s or '').lower())
    return ''.join(c for c in s if not unicodedata.combining(c))


def fix_rubric(tr: dict, rub: dict, rewrites: dict) -> dict:
    """Devuelve una copia de la rúbrica con:
    - superseded citando el último turno que menciona su opción antes del turno que la reemplaza
      (en train citan el turno del reemplazo; criterio igual al few-shot decisions.TR01.v2);
    - statement/topic reescritos (`rewrites['TRxx/dNN']`), si existen;
    - topic_plan: por tema, los turnos que mencionan sus opciones más las evidencias, en orden."""
    out = copy.deepcopy(rub)
    utts = tr['utterances']
    order = {u['id']: k for k, u in enumerate(utts)}
    by_id = {d['id']: d for d in out['decisions']}
    original = {d['id']: d['statement'] for d in out['decisions']}
    for d in out['decisions']:
        if d['state'] != 'superseded':
            continue
        succ = next((x for x in out['decisions'] if x.get('supersedes') == d['id']), None)
        limit = order[succ['evidence_id']] if succ else len(utts)
        hits = [u['id'] for u in utts[:limit] if _norm(d['statement']) in _norm(u['text'])]
        if hits:
            d['evidence_id'] = hits[-1]
    for d in out['decisions']:
        rw = rewrites.get(f"{rub['meeting_id']}/{d['id']}")
        if rw:
            d['statement'], d['topic'] = rw['statement'], rw['topic']
    plan: dict[str, set] = {}
    for d in out['decisions']:
        ids = plan.setdefault(d['topic'], set())
        ids.add(d['evidence_id'])
        ids.update(u['id'] for u in utts if _norm(original[d['id']]) in _norm(u['text']))
    out['topic_plan'] = [{'topic': t, 'evidence_ids': sorted(ids, key=order.get)} for t, ids in plan.items()]
    assert set(by_id) == {d['id'] for d in out['decisions']}
    return out
