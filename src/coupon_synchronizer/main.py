#!/usr/bin/env python3
from typing import Tuple
import re
import shutil
import sys
from pathlib import Path


COUPON_PATTERN = re.compile(r"^([a-zA-Z0-9]+)_(\d+,\d\d)([A-Z]{3})\.pdf$")


def parse_filename(name: str) -> Tuple[str, float, str]:
    groups = COUPON_PATTERN.match(name)
    if not groups:
        return None

    return groups.group(1), groups.group(2), groups.group(3)


def run_coupon_synchronizer(coupons_dir: Path, input_dir: Path) -> int:
    coupons_dir.mkdir(parents=True, exist_ok=True)
    input_dir.mkdir(parents=True, exist_ok=True)

    existing: dict[str, list[Path]] = {}
    for filename in coupons_dir.iterdir():
        if not filename.is_file():
            continue

        parsed = parse_filename(filename.name)
        if parsed is None:
            continue

        key = parsed[0]
        existing.setdefault(key, []).append(filename)

    for input_file in sorted(input_dir.iterdir()):
        if not input_file.is_file():
            continue

        parsed = parse_filename(input_file.name)
        if parsed is None:
            print(f"Skipping (no match): {input_file.name}")
            continue

        key, value, currency = parsed
        print(f"Processing: {input_file.name} ({value} {currency})")

        for old in existing.get(key, []):
            print(f"Removing old: {old.name}")
            old.unlink()
        existing.pop(key, None)

        target = coupons_dir / input_file.name
        shutil.move(str(input_file), str(target))
        print(f"Moved: {input_file.name} -> {target}")

    return 0



if __name__ == "__main__":
    cwd = Path.cwd()
    sys.exit(run_coupon_synchronizer(cwd / "coupons", cwd / "input"))
