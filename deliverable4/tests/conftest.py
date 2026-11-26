from pathlib import Path

import pytest

from minutes_agents.data import extract_dataset, load_split

REPO = Path(__file__).resolve().parents[2]
ZIP = REPO / 'GenAI Constrained+Tool use' / 'Fine Tuning.zip'


@pytest.fixture(scope='session')
def dataset_dir(tmp_path_factory):
    return extract_dataset(ZIP, tmp_path_factory.mktemp('dataset'))


@pytest.fixture(scope='session')
def train(dataset_dir):
    return load_split(dataset_dir, 'train')


@pytest.fixture(scope='session')
def test_split(dataset_dir):
    return load_split(dataset_dir, 'test')
