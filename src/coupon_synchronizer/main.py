#!/usr/bin/env python3
import sys
from pathlib import Path


def run_coupon_synchronizer(directory: Path):
    print(directory)


if __name__ == "__main__":
    sys.exit(run_coupon_synchronizer(Path.cwd()))
