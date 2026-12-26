#!/usr/bin/env python3
"""Check the concept lists: the remove list never overlaps the approved list,
and every user-added path is on the remove list.

Usage: check_lists.py [conceptsToRemove.txt conceptsToRemoveUserAdded.txt approved_concepts.txt]
"""
import csv
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
paths = sys.argv[1:4] or [os.path.join(here, n) for n in (
    "conceptsToRemove.txt", "conceptsToRemoveUserAdded.txt", "approved_concepts.txt")]


def read(path, first_csv_column=False):
    with open(path, newline="") as f:
        lines = [l.rstrip("\r\n") for l in f]
    lines = [l for l in lines if l.strip()]
    return [next(csv.reader([l]))[0] for l in lines] if first_csv_column else lines


remove, user_added, approved = read(paths[0]), read(paths[1]), set(read(paths[2], True))
rules = {
    "remove list paths that are also approved": [p for p in remove if p in approved],
    "user-added paths missing from the remove list": sorted(set(user_added) - set(remove)),
}
failed = False
for name, bad in rules.items():
    if bad:
        failed = True
        print(f"FAIL: {len(bad)} {name}")
        for p in bad[:20]:
            print("  " + p)
if failed:
    sys.exit(1)
print(f"OK: remove={len(remove)} user-added={len(user_added)} approved={len(approved)} (distinct paths)")
