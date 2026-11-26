"""Entregable 4: el Agente de Decisiones puede usar su propio modelo, prompt y few-shot."""
from fakes import FakeLLM, audit_route, dec_finish, dec_revised, task_finish

from minutes_agents.experiment import CONDITIONS, load_config
from minutes_agents.graph import run_meeting
from minutes_agents.prompts import load_prompt


def _systems(fake):
    return [messages[0]['content'] for messages, _ in fake.calls]


def test_decisions_uses_its_own_llm(m01):
    base = FakeLLM([task_finish, audit_route('decisions', flag='d01'), audit_route('finish')])
    ft = FakeLLM([dec_finish, dec_revised])
    run_meeting(m01, base, load_config('ft'), None, decisions_llm=ft)
    assert all(s.startswith('Eres el Agente de Decisiones') for s in _systems(ft))
    assert len(ft.calls) == 2  # paso inicial + revisión pedida por el Auditor
    assert not any(s.startswith('Eres el Agente de Decisiones') for s in _systems(base))


def test_default_config_unchanged(m01):
    fake = FakeLLM([dec_finish, task_finish, audit_route('finish')])
    out = run_meeting(m01, fake, load_config('full'), None)
    assert out['calls'] == 3
    dec_system = _systems(fake)[0]
    assert dec_system.startswith(load_prompt('decisions.v2').text)
    assert 'EJEMPLO DE REFERENCIA' in dec_system


def test_ft_prompt_and_no_fewshot(m01):
    for cond in ('prompt_only', 'ft'):
        fake = FakeLLM([dec_finish, task_finish, audit_route('finish')])
        run_meeting(m01, fake, load_config(cond), None)
        dec_system = _systems(fake)[0]
        assert dec_system == load_prompt('decisions.v3').text
        assert 'EJEMPLO DE REFERENCIA' not in dec_system
        assert 'EJEMPLO DE REFERENCIA' in _systems(fake)[1]  # Tareas conserva su few-shot


def test_conditions_include_d4():
    assert 'prompt_only' in CONDITIONS and 'ft' in CONDITIONS
    assert load_config('ft').decisions_model == 'ministral-3-decisions-ft'
    assert load_config('prompt_only').decisions_model is None
