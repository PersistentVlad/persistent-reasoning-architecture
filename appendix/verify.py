# Copyright (c) 2026 Vladislav Bliznyukov
# Licensed under the MIT License.
"""Run each workshop's own tests and compare fresh evidence with the public record."""

import argparse
import ast
import difflib
from pathlib import Path
import re
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKSHOPS = {
    "A0": ("A0_identity_skeleton", "code/run_minimal_loop.py"),
    "A1": ("A1_identity_formalization", "code/demo_merge_scenarios.py"),
    "A2": ("A2_hieroglyphic_calculator", "code/src/demo_runs.py"),
}
PAGES = ("README.md", "AIContext.md", "claims.md", "invariants.md",
         "limitations.md", "pr_light_mapping.md", "runs/README.md")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def cases(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from cases(item)
        else:
            yield item


def check_documentation(folder, key, test_names):
    for page in PAGES:
        path = folder / page
        body = path.read_text(encoding="utf-8")
        require(body.strip(), f"Empty page {path}")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" not in target:
                require((path.parent / target.split("#")[0]).exists(), f"{page} missing {target}")

    rows = (folder / "claims.md").read_text(encoding="utf-8").splitlines()
    ids = set()
    for row in rows:
        if not row.startswith("| " + key + "-C"):
            continue
        claim = row.split("|")[1].strip()
        require(re.fullmatch(key + r"-C\d{2}", claim) and claim not in ids, f"Bad claim ID {claim}")
        ids.add(claim)
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", row)
        require(len(links) == 3, f"{claim} needs implementation, test and evidence")
        (symbol, source), (method, test), (_, evidence) = links
        require(source.startswith("code/") and test.startswith("tests/"), f"{claim} invalid paths")
        tree = ast.parse((folder / source).read_text(encoding="utf-8"))
        require(any(getattr(node, "name", None) == symbol for node in ast.walk(tree)),
                f"{claim} missing symbol {symbol}")
        require((Path(test).stem, method) in test_names, f"{claim} missing test {method}")
        require(evidence.startswith("runs/sample_outputs/") and evidence.endswith(".txt"),
                f"{claim} needs a current transcript")
    require(ids, f"No claims in {folder.name}")
    return len(ids)


def verify(key):
    name, demo = WORKSHOPS[key]
    folder = ROOT / "appendix" / name
    print(f"Checking {key}", flush=True)
    suite = unittest.TestLoader().discover(str(folder / "tests"))
    tests = {(test.__class__.__module__, test._testMethodName) for test in cases(suite)}
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    require(result.testsRun and result.wasSuccessful() and not result.skipped,
            f"{key} needs a complete passing test run")
    count = check_documentation(folder, key, tests)
    samples = sorted((folder / "runs" / "sample_outputs").glob("*.txt"))
    expected = "".join(path.read_text(encoding="utf-8") for path in samples)
    require(expected, f"{key} missing evidence")
    module = ".".join((folder / demo).relative_to(ROOT).with_suffix("").parts)
    for args, cwd in ((["-m", module], ROOT), ([demo], folder)):
        output = subprocess.check_output([sys.executable, "-X", "utf8", *args], cwd=cwd, encoding="utf-8")
        if output != expected:
            diff = difflib.unified_diff(expected.splitlines(True), output.splitlines(True),
                                        fromfile="recorded", tofile="observed")
            raise SystemExit("".join(diff))
    print(f"{key} passed | {result.testsRun} tests | {count} claims | {len(samples)} transcripts", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workshop", nargs="?", choices=WORKSHOPS)
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT))
    for workshop in ([args.workshop] if args.workshop else WORKSHOPS):
        verify(workshop)
