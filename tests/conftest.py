from collections.abc import Iterable
from pathlib import Path
from random import choice, randrange
from string import ascii_letters

import pytest

from coupon_synchronizer.main import run_coupon_synchronizer


class AppEnvironment:
    def __init__(self, start_directory: Path):
        self.start_directory = start_directory
        self.input_dir = start_directory / "input"
        self.input_dir.mkdir()

        self.coupons_dir = start_directory / "coupons"
        self.coupons_dir.mkdir()

    def input_files(self) -> list[str]:
        return sorted(p.name for p in self.input_dir.iterdir() if p.is_file())

    def coupons_files(self) -> list[str]:
        return sorted(p.name for p in self.coupons_dir.iterdir() if p.is_file())

    def add_input_file(self, name: str, value: int, currency: str) -> Path:
        file = self.input_dir / f'{name}_{value:.2f}{currency}'
        file.write_text("")
        return file

    def add_coupon_file(self, name: str, value: int, currency: str) -> Path:
        file = self.coupons_dir / f'{name}_{value:.2f}{currency}'
        file.write_text("")
        return file

    def add_input_files(self, filenames: Iterable[str]) -> list[Path]:
        for filename in filenames:
            file = self.input_dir / filename
            file.write_text("")

        return self.input_files()

    def add_coupon_files(self, filenames: Iterable[str]) -> list[Path]:
        for filename in filenames:
            file = self.coupons_dir / filename
            file.write_text("")

        return self.coupons_files()

    def run(self):
        return run_coupon_synchronizer(self.coupons_dir, self.input_dir)


@pytest.fixture
def env(tmp_path) -> AppEnvironment:
    return AppEnvironment(tmp_path)


def generate_random_string(length: int = 7) -> str:
    return "".join(choice(ascii_letters) for _ in range(length))


def generate_random_int(start: int = 4, end: int = 7) -> int:
    return randrange(start, end)


def create_coupon_name(name: str = None, value: int = None) -> str:
    if name is None:
        name = generate_random_string()

    if value is None:
        value = generate_random_int(1, 3) * 100

    return f"{name}_{value},00PLN.pdf"
