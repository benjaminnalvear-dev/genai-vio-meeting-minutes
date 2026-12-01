import copy

from ft_data.separation import separation_report


def _tr(mid, texts):
    return {'meeting_id': mid, 'utterances': [{'id': f'u{i:02d}', 'speaker': 'S', 'text': t}
                                              for i, t in enumerate(texts, 1)]}


def test_separation_flags_copy(test_split):
    trs, _ = test_split
    copied = copy.deepcopy(trs['M01'])
    copied['meeting_id'] = 'SY999'
    rep = separation_report({'SY999': copied}, trs)
    assert rep['max_ngram_overlap'] > 0.05 and rep['worst_pair'] == ['SY999', 'M01']


def test_separation_distinct_and_shared_ids():
    a = {'A1': _tr('A1', ['uno dos tres cuatro cinco seis siete ocho nueve diez'])}
    b = {'B1': _tr('B1', ['once doce trece catorce quince dieciseis diecisiete dieciocho'])}
    rep = separation_report(a, b)
    assert rep['max_ngram_overlap'] == 0 and rep['shared_ids'] == []
    assert separation_report(a, {'A1': b['B1']})['shared_ids'] == ['A1']


def test_overlapping_ids_flags_only_copies(test_split):
    from ft_data.separation import overlapping_ids
    trs, _ = test_split
    copied = copy.deepcopy(trs['M01'])
    copied['meeting_id'] = 'TR99'
    other = _tr('TR98', ['palabras totalmente distintas que no aparecen en ninguna reunion de prueba hoy'])
    assert overlapping_ids({'TR99': copied, 'TR98': other}, trs, threshold=0.05) == ['TR99']
