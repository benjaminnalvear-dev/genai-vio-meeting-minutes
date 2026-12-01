import copy

from ft_data.validate import validate_meeting


def _tr(n=32):
    return {'meeting_id': 'SY001', 'meeting_date': '2026-06-01', 'title': 'Compra de equipos',
            'participants': ['Speaker 01', 'Speaker 02', 'Speaker 03'],
            'utterances': [{'id': f'u{i:02d}', 'timestamp': f'00:{i:02d}:00',
                            'speaker': f'Speaker 0{1 + i % 3}', 'text': f'turno {i}'}
                           for i in range(1, n + 1)]}


def _d(i, topic, statement, state, ev, supersedes=None, condition=None):
    return {'id': f'd{i:02d}', 'topic': topic, 'statement': statement, 'state': state,
            'condition': condition, 'supersedes': supersedes, 'evidence_id': ev}


def _rub():
    decisions = [
        _d(1, 'Proveedor', 'Comprar los notebooks al proveedor local de siempre', 'superseded', 'u04'),
        _d(2, 'Proveedor', 'Comprar los notebooks por convenio marco del Estado', 'final', 'u09', 'd01'),
        _d(3, 'Garantía', 'Contratar la garantía extendida de tres años para todos', 'rejected', 'u12'),
        _d(4, 'Capacitación', 'Definir si habrá capacitación para el uso de los equipos', 'pending', 'u20'),
    ]
    return {'meeting_id': 'SY001', 'evaluation_notes': [],
            'decisions': decisions,
            'tasks': [{'id': 't01', 'description': 'Pedir la cotización', 'assignee': 'Speaker 02',
                       'deadline': None, 'condition': None, 'state': 'final', 'evidence_id': 'u10'}],
            'topic_plan': [{'topic': 'Proveedor', 'evidence_ids': ['u04', 'u05', 'u09']},
                           {'topic': 'Garantía', 'evidence_ids': ['u11', 'u12']},
                           {'topic': 'Capacitación', 'evidence_ids': ['u19', 'u20']}]}


def test_valid_meeting_has_no_errors():
    assert validate_meeting(_tr(), _rub()) == []


def test_unknown_evidence_is_reported():
    rub = _rub()
    rub['decisions'][2]['evidence_id'] = 'u99'
    errs = validate_meeting(_tr(), rub)
    assert any('d03' in e and 'evidence' in e for e in errs)


def test_supersedes_must_point_to_same_topic():
    rub = _rub()
    rub['decisions'][1]['supersedes'] = 'd03'
    errs = validate_meeting(_tr(), rub)
    assert any('d02' in e and 'supersedes' in e for e in errs)


def test_superseded_needs_a_successor():
    rub = _rub()
    rub['decisions'][1]['supersedes'] = None
    errs = validate_meeting(_tr(), rub)
    assert any('d01' in e and 'successor' in e for e in errs)


def test_short_statement_is_reported():
    rub = _rub()
    rub['decisions'][3]['statement'] = 'capacitación'
    errs = validate_meeting(_tr(), rub)
    assert any('d04' in e and 'statement' in e for e in errs)


def test_superseded_cannot_cite_successor_turn():
    rub = _rub()
    rub['decisions'][0]['evidence_id'] = 'u09'
    errs = validate_meeting(_tr(), rub)
    assert any('d01' in e and 'same turn' in e for e in errs)


def test_decision_evidence_must_be_in_topic_plan():
    rub = _rub()
    rub['topic_plan'][1]['evidence_ids'] = ['u11']
    errs = validate_meeting(_tr(), rub)
    assert any('d03' in e and 'topic_plan' in e for e in errs)


def test_turn_count_out_of_range():
    errs = validate_meeting(_tr(20), copy.deepcopy(_rub()))
    assert any('turns' in e for e in errs)


def test_meeting_id_mismatch():
    rub = _rub()
    rub['meeting_id'] = 'SY002'
    assert any('meeting_id' in e for e in validate_meeting(_tr(), rub))
