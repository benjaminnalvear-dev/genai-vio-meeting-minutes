"""Validación estructural de una reunión sintética (transcripción + rúbrica gold).

Uso: python -m ft_data.validate <carpeta con *_transcript.json y *_rubric.json>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

STATES = {'final', 'superseded', 'rejected', 'pending'}
DECISION_KEYS = ['id', 'topic', 'statement', 'state', 'condition', 'supersedes', 'evidence_id']
TASK_KEYS = ['id', 'description', 'assignee', 'deadline', 'condition', 'state', 'evidence_id']
MIN_TURNS, MAX_TURNS = 30, 46
MIN_WORDS, MAX_WORDS = 6, 20


def validate_meeting(tr: dict, rub: dict) -> list[str]:
    errs: list[str] = []
    mid = tr.get('meeting_id')
    if rub.get('meeting_id') != mid:
        errs.append(f'meeting_id mismatch: {mid} vs {rub.get("meeting_id")}')
    utts = tr.get('utterances') or []
    ids = [u.get('id') for u in utts]
    if len(set(ids)) != len(ids):
        errs.append('duplicate utterance ids')
    if not MIN_TURNS <= len(utts) <= MAX_TURNS:
        errs.append(f'turns: {len(utts)} outside {MIN_TURNS}-{MAX_TURNS}')
    if not tr.get('participants'):
        errs.append('participants empty')
    id_set = set(ids)

    decisions = rub.get('decisions') or []
    by_id = {d.get('id'): d for d in decisions}
    successors = {d.get('supersedes') for d in decisions if d.get('supersedes')}
    plan = {p.get('topic'): set(p.get('evidence_ids') or []) for p in rub.get('topic_plan') or []}
    for p in rub.get('topic_plan') or []:
        bad = [e for e in p.get('evidence_ids') or [] if e not in id_set]
        if bad:
            errs.append(f'topic_plan {p.get("topic")}: unknown evidence {bad}')

    for d in decisions:
        did = d.get('id')
        if list(d) != DECISION_KEYS:
            errs.append(f'{did}: keys {list(d)} != {DECISION_KEYS}')
        if d.get('state') not in STATES:
            errs.append(f'{did}: invalid state {d.get("state")}')
        if d.get('evidence_id') not in id_set:
            errs.append(f'{did}: unknown evidence {d.get("evidence_id")}')
        n_words = len(str(d.get('statement') or '').split())
        if not MIN_WORDS <= n_words <= MAX_WORDS:
            errs.append(f'{did}: statement has {n_words} words (expected {MIN_WORDS}-{MAX_WORDS})')
        sup = d.get('supersedes')
        if sup is not None:
            prev = by_id.get(sup)
            if prev is None or prev.get('topic') != d.get('topic') or prev.get('state') != 'superseded':
                errs.append(f'{did}: supersedes {sup} is not a superseded decision of the same topic')
            elif prev.get('evidence_id') == d.get('evidence_id'):
                errs.append(f'{sup}: superseded decision cites the same turn as its successor {did}')
        if d.get('state') == 'superseded' and did not in successors:
            errs.append(f'{did}: superseded decision without successor')
        if d.get('topic') not in plan:
            errs.append(f'{did}: topic {d.get("topic")!r} missing from topic_plan')
        elif d.get('evidence_id') not in plan[d.get('topic')]:
            errs.append(f'{did}: evidence {d.get("evidence_id")} not listed in topic_plan')

    for t in rub.get('tasks') or []:
        if list(t) != TASK_KEYS:
            errs.append(f'{t.get("id")}: keys {list(t)} != {TASK_KEYS}')
        if t.get('evidence_id') not in id_set:
            errs.append(f'{t.get("id")}: unknown evidence {t.get("evidence_id")}')
    return errs


def validate_dir(folder: Path) -> dict[str, list[str]]:
    out = {}
    for tp in sorted(Path(folder).glob('*_transcript.json')):
        rp = tp.with_name(tp.name.replace('_transcript', '_rubric'))
        if not rp.exists():
            out[tp.name] = ['missing rubric']
            continue
        try:
            tr = json.loads(tp.read_text(encoding='utf-8'))
            rub = json.loads(rp.read_text(encoding='utf-8'))
        except (ValueError, UnicodeDecodeError) as exc:
            out[tp.name] = [f'invalid json: {exc}']
            continue
        out[tp.name] = validate_meeting(tr, rub)
    return out


if __name__ == '__main__':
    results = validate_dir(Path(sys.argv[1]))
    bad = {k: v for k, v in results.items() if v}
    for name, errs in bad.items():
        print(name)
        for e in errs:
            print('   ', e)
    print(f'{len(results)} meetings, {len(bad)} with errors')
    sys.exit(1 if bad else 0)
