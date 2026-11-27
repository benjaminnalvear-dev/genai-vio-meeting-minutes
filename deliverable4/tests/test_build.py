import json

from jsonschema import Draft202012Validator

from minutes_agents.agents.base import RunConfig, user_message
from minutes_agents.agents.decisions import TOOLS, output
from minutes_agents.prompts import load_prompt
from minutes_agents.schemas import step_schema
from minutes_agents.tools import find_revision_cues

from ft_data.build import filter_by_length, trajectory
from ft_data.fix_train import fix_rubric

DECISION_KEYS = ['id', 'topic', 'statement', 'state', 'condition', 'supersedes', 'evidence_id']
SYSTEM = load_prompt('decisions.v3').text


def _tr01(train):
    trs, gold = train
    return trs['TR01'], fix_rubric(trs['TR01'], gold['TR01'], {})


def test_trajectory_shape(train):
    tr, rub = _tr01(train)
    msgs = trajectory(tr, rub, SYSTEM)
    assert [m['role'] for m in msgs] == ['system', 'user', 'assistant', 'user', 'assistant']
    assert msgs[0]['content'] == SYSTEM
    assert msgs[1]['content'] == user_message(tr)
    assert msgs[3]['content'] == 'OBSERVACIONES:\n' + json.dumps([find_revision_cues(tr)], ensure_ascii=False)


def test_key_order(train):
    tr, rub = _tr01(train)
    step2 = json.loads(trajectory(tr, rub, SYSTEM)[4]['content'])
    assert list(step2) == ['thought', 'action', 'tool_calls', 'topic_plan', 'decisions']
    assert all(list(d) == DECISION_KEYS for d in step2['decisions'])
    assert step2['decisions'] == rub['decisions']


def test_steps_valid_against_schema(train):
    tr, rub = _tr01(train)
    msgs = trajectory(tr, rub, SYSTEM)
    out = output(tr, {}, RunConfig('ft'))
    s1 = step_schema(tr, TOOLS, out, allow_tools=True, with_thought=True)
    s2 = step_schema(tr, TOOLS, out, allow_tools=False, with_thought=True)
    assert Draft202012Validator(s1).is_valid(json.loads(msgs[2]['content']))
    assert Draft202012Validator(s2).is_valid(json.loads(msgs[4]['content']))
    assert json.loads(msgs[2]['content'])['action'] == 'call_tools'


def test_fix_superseded_cites_last_mention_before_replacement(train):
    _, rub = _tr01(train)
    by_stmt = {d['statement']: d for d in rub['decisions']}
    assert by_stmt['taller presencial']['evidence_id'] == 'u05'
    assert by_stmt['guía digital']['evidence_id'] == 'u09'
    assert by_stmt['taller híbrido']['evidence_id'] == 'u19'  # final no cambia


def test_fix_applies_rewrites_and_builds_topic_plan(train):
    trs, gold = train
    rw = {'TR01/d01': {'statement': 'Realizar la capacitación en modalidad de taller presencial',
                       'topic': 'Modalidad de la capacitación'},
          'TR01/d02': {'statement': 'Realizar la capacitación en modalidad de taller híbrido',
                       'topic': 'Modalidad de la capacitación'}}
    rub = fix_rubric(trs['TR01'], gold['TR01'], rw)
    assert rub['decisions'][0]['statement'].endswith('taller presencial')
    assert rub['decisions'][1]['supersedes'] == 'd01'
    plan = {p['topic']: p['evidence_ids'] for p in rub['topic_plan']}
    for d in rub['decisions']:
        assert d['evidence_id'] in plan[d['topic']]
    order = [u['id'] for u in trs['TR01']['utterances']]
    for ids in plan.values():
        assert ids == sorted(ids, key=order.index)
    assert gold['TR01']['decisions'][0]['statement'] == 'taller presencial'  # no muta la entrada


def test_overlong_dropped():
    exs = [{'id': 'a', 'text': 'x' * 5}, {'id': 'b', 'text': 'x' * 50}]
    kept, dropped = filter_by_length(exs, lambda e: len(e['text']), max_len=10)
    assert [e['id'] for e in kept] == ['a'] and dropped == ['b']


def test_dedupe_identical_transcripts(train):
    from ft_data.build import dedupe_transcripts
    trs, _ = train
    keep = dedupe_transcripts(trs)
    assert 'TR01' in keep and 'TR21' not in keep and 'TR41' not in keep
    texts = [tuple(u['text'] for u in trs[m]['utterances']) for m in keep]
    assert len(texts) == len(set(texts))
