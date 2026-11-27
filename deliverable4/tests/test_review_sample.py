from ft_data.review_sample import pick_sample, render_sample


def _m(mid):
    tr = {'meeting_id': mid, 'title': 't', 'meeting_date': '2026-01-01', 'participants': ['S1'],
          'utterances': [{'id': 'u01', 'timestamp': '00:00:01', 'speaker': 'S1', 'text': 'hola'}]}
    rub = {'decisions': [{'id': 'd01', 'topic': 'T', 'statement': 's', 'state': 'final',
                          'condition': None, 'supersedes': None, 'evidence_id': 'u01'}]}
    return tr, rub


def test_pick_sample_is_seeded_and_sized():
    syn = [f'SY{i:03d}' for i in range(1, 51)]
    trn = [f'TR{i:02d}' for i in range(1, 51)]
    a = pick_sample(syn, trn, n_syn=20, n_train=10, seed=42)
    assert a == pick_sample(syn, trn, n_syn=20, n_train=10, seed=42)
    assert len(a) == 30 and sum(m.startswith('SY') for m in a) == 20


def test_render_sample_one_csv_row_per_decision():
    data = {m: _m(m) for m in ('SY001', 'TR01')}
    md, rows = render_sample(['SY001', 'TR01'], data)
    assert 'SY001' in md and 'u01' in md and 'hola' in md
    assert [r['meeting_id'] for r in rows] == ['SY001', 'TR01']
    assert set(rows[0]) == {'meeting_id', 'decision_id', 'statement_ok', 'state_ok', 'evidence_ok', 'notes'}
    assert rows[0]['statement_ok'] == ''
