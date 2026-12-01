"""Muestra los mensajes entre agentes de una corrida y compara las actas del agente base y del afinado.

Uso (desde Colab o la terminal):
  python deliverable4/scripts/show_trace.py trace prompt_only [--meeting M01] [--dir /content/d4_video]
  python deliverable4/scripts/show_trace.py trace ft
  python deliverable4/scripts/show_trace.py compare
"""
from __future__ import annotations

import argparse
import glob
import json
import textwrap

NAMES = {'prompt_only': 'AGENTE BASE (pesos originales)', 'ft': 'AGENTE AFINADO (QLoRA)'}


def short(s: str, n: int = 160) -> str:
    return s if len(s) <= n else s[:n] + '…'


def find(pattern: str) -> str:
    hits = glob.glob(pattern, recursive=True)
    if not hits:
        raise FileNotFoundError(pattern)
    return hits[0]


def trace(cond: str, meeting: str, root: str) -> None:
    path = find(f'{root}/traces/**/{cond}/{meeting}.jsonl')
    print('#' * 90)
    print(f'#  {NAMES.get(cond, cond)} · reunión {meeting}')
    print('#' * 90)
    for line in open(path, encoding='utf-8'):
        e = json.loads(line)
        ag = e['agent']
        if ag in ('decisions', 'tasks', 'auditor'):
            print(f"\n[{ag} · paso {e['step']}] {e['action']}")
            if e.get('thought'):
                print(textwrap.indent(textwrap.fill('pensamiento: ' + short(e['thought'], 260), 110), '   '))
            for tc, obs in zip(e.get('tool_calls') or [], e.get('observations') or []):
                print(f"   -> herramienta {tc['tool']}({tc.get('evidence_id') or tc.get('name') or ''})")
                print(f"      <- {short(json.dumps(obs, ensure_ascii=False))}")
            out = e.get('output') or {}
            for d in out.get('decisions', []):
                sup = f" reemplaza a {d['supersedes']}" if d.get('supersedes') else ''
                print(f"   {d['id']} [{d['state']}] {d['evidence_id']}{sup}: {short(d['statement'], 90)}")
            for t in out.get('tasks', []):
                print(f"   {t['id']} {t.get('assignee')} · {t.get('deadline')} · {t['evidence_id']}: {short(t['description'], 70)}")
            if 'route' in out:
                print(f"   ruta propuesta por el Auditor: {out['route']}")
        elif ag == 'guard':
            print(f"=== [baranda {e.get('guard')}] {e.get('item_id')}: {e.get('problem')} -> {e.get('reason')}")
        elif ag == 'router':
            print(f"=== [router] ruta = {e.get('route')} · marcados = {e.get('flagged')}")
        elif ag == 'finalize':
            print(f"\n=== [finalize] {e.get('decisions')} decisiones, {e.get('tasks')} tareas, {e.get('audit_rounds')} rondas")
            for a in e.get('mechanical_actions') or []:
                print('    ' + a)


def compare(meeting: str, root: str) -> None:
    for cond in ('prompt_only', 'ft'):
        r = json.load(open(find(f'{root}/results/**/{cond}/{meeting}.json'), encoding='utf-8'))
        print(f'\n--- Decisiones finales · {NAMES[cond]}')
        for d in r['parsed']['decisions']:
            sup = f" (reemplaza a {d['supersedes']})" if d.get('supersedes') else ''
            print(f"  {d['id']} [{d['state']:>10}] {d['evidence_id']}{sup}  {d['statement'][:85]}")
    s = json.load(open(find(f'{root}/results/**/summary.json'), encoding='utf-8'))
    print()
    for cond in ('prompt_only', 'ft'):
        pm = s[cond]['extended']['per_meeting'][meeting]
        print(f"{NAMES[cond]:32s} decision F1 {pm['decisions_f1']:.2f} · F1 estricto {pm['strict_f1']:.2f}")


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('what', choices=['trace', 'compare'])
    ap.add_argument('cond', nargs='?', default='ft')
    ap.add_argument('--meeting', default='M01')
    ap.add_argument('--dir', default='/content/d4_video')
    a = ap.parse_args()
    trace(a.cond, a.meeting, a.dir) if a.what == 'trace' else compare(a.meeting, a.dir)
