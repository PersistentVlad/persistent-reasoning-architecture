# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Compatibility for 'cd code && python -m unittest discover -s tests'."""

from pathlib import Path
import sys


def load_tests(loader, standard_tests, pattern):
    root = Path(__file__).resolve().parents[4]
    sys.path.insert(0, str(root))
    try:
        tests = Path(__file__).resolve().parents[2] / "tests"
        return loader.discover(str(tests), pattern="test_*.py", top_level_dir=str(tests))
    finally:
        sys.path.remove(str(root))
