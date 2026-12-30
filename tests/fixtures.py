import pytest
from pathlib import Path


@pytest.fixture
def input_dir(tmp_path):
    directory = tmp_path / "input"
    directory.mkdir()

    return directory


@pytest.fixture
def base_dir(tmp_path):
    directory = tmp_path / "db"
    directory.mkdir()

    return directory


@pytest.fixture
def run_directory(input_dir, base_dir):
    return input_dir, base_dir
