from ft_data.render import render_ollama


def test_render_matches_template():
    msgs = [{'role': 'system', 'content': 's'}, {'role': 'user', 'content': 'u'},
            {'role': 'assistant', 'content': 'a1'}, {'role': 'user', 'content': 'o'},
            {'role': 'assistant', 'content': 'a2'}]
    segs = render_ollama(msgs)
    assert ''.join(t for t, _ in segs) == '<s>[SYSTEM_PROMPT]s[/SYSTEM_PROMPT][INST]u[/INST]a1</s>[INST]o[/INST]a2</s>'
    assert [t for t, loss in segs if loss] == ['a1</s>', 'a2</s>']


def test_render_rejects_unknown_role():
    import pytest
    with pytest.raises(ValueError):
        render_ollama([{'role': 'tool', 'content': 'x'}])
