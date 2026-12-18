#!/usr/bin/env python3
"""Read-only verification of SURFPOT train/validation/test partitions.

Run: python check_partitions.py
Requires: Python standard library only.
"""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PARTITIONS = ("train", "validation", "test")
EXPECTED = {"train": 36540, "validation": 10440, "test": 5220}
CLASSES = {"01", "03", "04", "DD", "MM", "UU"}
EXPECTED_PER_CLASS = {"train": 6090, "validation": 1740, "test": 870}

def main():
    vessels = {}
    vessel_segments = {}
    image_names = {}
    all_ok = True
    for part in PARTITIONS:
        csv_path = ROOT / f"{part}.csv"
        folder = ROOT / part
        if not csv_path.is_file() or not folder.is_dir():
            print(f"FAIL {part}: missing CSV or image directory")
            all_ok = False
            vessels[part] = set()
            vessel_segments[part] = set()
            image_names[part] = set()
            continue
        with csv_path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if not {"image", "type"}.issubset(reader.fieldnames or []):
                print(f"FAIL {part}: CSV requires image and type columns")
                all_ok = False
                vessels[part] = set()
                continue
            rows = list(reader)
        names = [row["image"].strip() for row in rows]
        image_names[part] = {Path(name).name.casefold() for name in names}
        labels = Counter(row["type"].strip() for row in rows)
        parsed = [Path(name).name.split("_") for name in names]
        malformed = [name for name, fields in zip(names, parsed)
                     if len(fields) < 3 or not fields[0] or not fields[1]]
        vessels[part] = {fields[0].upper() for fields in parsed if len(fields) >= 3}
        vessel_segments[part] = {(fields[0].upper(), fields[1].upper())
                                 for fields in parsed if len(fields) >= 3}
        missing = [name for name in names if not (folder / name).is_file()]
        duplicate_count = len(names) - len(set(names))
        bad_paths = [name for name in names if Path(name).is_absolute() or ".." in Path(name).parts]
        image_count = sum(p.is_file() and p.suffix.lower() == ".png" for p in folder.rglob("*"))
        ok = (len(rows) == EXPECTED[part] and image_count == EXPECTED[part]
              and not missing and not duplicate_count and not bad_paths and not malformed
              and set(labels) == CLASSES
              and all(labels[c] == EXPECTED_PER_CLASS[part] for c in CLASSES))
        all_ok &= ok
        print(f"{part.upper()}: {'PASS' if ok else 'FAIL'} | rows={len(rows)} | PNGs={image_count} | "
              f"vessels={len(vessels[part])} | vessel-segments={len(vessel_segments[part])} | missing={len(missing)} | duplicates={duplicate_count}")
        print("  classes:", dict(sorted(labels.items())))
        if bad_paths: print("  unsafe/relative-parent paths:", bad_paths[:5])
        if missing: print("  missing examples:", missing[:5])
        if malformed: print("  malformed filenames:", malformed[:5])
    print("\n=== CROSS-PARTITION LEAKAGE AUDIT ===")
    checks = (
        ("individual IDs", vessels),
        ("individual-segment pairs", vessel_segments),
        ("image filenames", image_names),
    )
    for i, a in enumerate(PARTITIONS):
        for b in PARTITIONS[i + 1:]:
            for label, mapping in checks:
                shared = mapping[a] & mapping[b]
                if shared:
                    all_ok = False
                    print(f"LEAKAGE DETECTED: {a} vs {b}: {len(shared)} shared {label}")
                    for item in sorted(shared, key=str):
                        print("   ", item)
                else:
                    print(f"PASS: {a} vs {b}: no shared {label}")
    print("OVERALL:", "PASS" if all_ok else "FAIL")
    return 0 if all_ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
