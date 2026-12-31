#!/usr/bin/env python3
import sys
from pathlib import Path


def run_coupon_synchronizer(coupons_dir: Path, input_dir: Path):
    pass


if __name__ == "__main__":
    cwd = Path.cwd()
    sys.exit(run_coupon_synchronizer(cwd / "coupons", cwd / "input"))
