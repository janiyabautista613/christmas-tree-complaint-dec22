#!/usr/bin/env python3
"""Gate tests for the Christmas tree complaint entry.

Run: python3 tests/test_line.py   (or: python3 -m pytest tests/)
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from main import LINE, MAX_CHARS, validate  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


def test_within_gate():
    assert 1 <= len(LINE) <= MAX_CHARS == 200, len(LINE)


def test_one_line_not_blank():
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE and LINE.strip()


def test_utf8():
    assert LINE.encode("utf-8").decode("utf-8") == LINE


def test_tree_voice_and_grievances():
    low = LINE.lower()
    for needle in ("crooked star", "lights", "angel", "water bowl", "december 1st"):
        assert needle in low, needle
    assert "i've held" in low  # first person: the tree itself speaks


def test_twist_in_last_words():
    assert LINE.endswith("got cookies and milk.")


def test_line_txt_matches():
    with open(os.path.join(ROOT, "line.txt"), encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == LINE


def test_validate_rejects_bad_entries():
    for bad in ("", "   ", "two\nlines", "x" * 201):
        try:
            validate(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"validate accepted {bad!r}")


def test_owner_wallet_present():
    import json

    with open(os.path.join(ROOT, ".makefun", "owner.json"), encoding="utf-8") as fh:
        owner = json.load(fh)
    assert owner["wallet"] == "3zq4NV4vmJKxQv8JnXG5g849BzygcCd7rv49FxUanxsz"


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    for name, fn in tests:
        fn()
        print(f"PASS {name}")
    print(f"\n{len(tests)}/{len(tests)} tests passed; line is {len(LINE)}/200 characters")
