from pathlib import Path
import pytest
from coupon_synchronizer.main import run_coupon_synchronizer


class AppEnvironment:
    def __init__(self, start_directory: Path):
        self.start_directory = start_directory
        self.input_dir = start_directory / "input"
        self.input_dir.mkdir()

        self.coupons_dir = start_directory / "coupons"
        self.coupons_dir.mkdir()

    def input_files(self) -> list[Path]:
        return sorted(self.input_dir.iterdir())

    def coupons_files(self) -> list[Path]:
        return sorted(self.coupons_dir.iterdir())

    def add_input_file(self, name: str, value: int, currency: str) -> Path:
        file = self.input_dir / f'{name}_{value:.2f}{currency}'
        return file

    def add_coupon_file(self, name: str, value: int, currency: str) -> Path:
        file = self.coupons_dir / f'{name}_{value:.2f}{currency}'
        return file

    def run(self):
        run_coupon_synchronizer(self.start_directory)


@pytest.fixture
def env(tmp_path) -> AppEnvironment:
    return AppEnvironment(tmp_path)
