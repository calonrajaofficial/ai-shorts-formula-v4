#!/usr/bin/env python3
"""Frozen scorer — AI Shorts Formula v4 (W-RULE-01).

FROZEN: do not edit to make a score look better. If it fails, fix the
entry, not this file. Run from the build dir: python3 score.py

Checks (all must pass):
  1. `node main.ts` runs twice, exit 0 both times.
  2. /output/entry.txt is byte-identical across both runs.
  3. Character count (Python len, UTF-8 chars) is 1-280, counted twice.
  4. Every required token is present IN THE JUDGED TEXT (entry.txt),
     not only in a comment: template bracket, font, generate tool,
     @-clock times, highlight reason, loop-back ending, series carry-over.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

BUILD_DIR = Path(__file__).resolve().parent
MAIN_TS = BUILD_DIR / "main.ts"
ENTRY = Path("/output/entry.txt")

REQUIRED_TOKENS = [
    "[alarm HH:MM]",   # criterion 1/2: hook as a reusable template
    "$[a]->$[b]",      # criterion 2: opening frame as a template
    "Anton",           # criterion 3: font name
    "Pika",            # criterion 5: generate tool
    "swap@02:00",      # criterion 4: overnight clock time, unambiguous
    "yellow=money/time",  # criterion 3: why those words are highlighted
    "ask->loop",       # criterion 4: ending loops back
    "Locks repeat",    # task: the three locks carry to the next Short
]

EXPECTED_CHARS = 275


def run_once() -> str:
    r = subprocess.run(
        ["node", "main.ts"],
        cwd=BUILD_DIR,
        capture_output=True,
        text=True,
        timeout=60,
    )
    if r.returncode != 0:
        raise SystemExit(f"FAIL: node main.ts exit {r.returncode}\n{r.stderr}")
    return r.stdout.strip()


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    failures = []
    if not MAIN_TS.exists():
        print("FAIL: main.ts missing")
        return 1

    out1 = run_once()
    data1 = ENTRY.read_bytes()
    out2 = run_once()
    data2 = ENTRY.read_bytes()

    print(f"run 1 stdout: {out1}")
    print(f"run 2 stdout: {out2}")
    print(f"run 1 sha256: {sha(data1)}")
    print(f"run 2 sha256: {sha(data2)}")
    if data1 != data2:
        failures.append("runner output not byte-identical across 2 runs")
    else:
        print("PASS: runner 2x byte-identical")

    text1 = data1.decode("utf-8")
    text2 = data2.decode("utf-8")
    n1, n2 = len(text1), len(text2)
    print(f"chars run 1: {n1}, run 2: {n2} (expected {EXPECTED_CHARS})")
    if n1 != n2:
        failures.append("character count differs between runs")
    if not (1 <= n1 <= 280):
        failures.append(f"gate: {n1} chars outside 1-280")
    else:
        print("PASS: 1-280 gate")
    if n1 != EXPECTED_CHARS:
        failures.append(f"expected {EXPECTED_CHARS} chars, got {n1}")

    for tok in REQUIRED_TOKENS:
        if tok in text1:
            print(f"PASS: token in judged text: {tok!r}")
        else:
            failures.append(f"required token missing from judged text: {tok!r}")

    print("---- formula (judged text) ----")
    print(text1)
    print("---- end ----")
    if failures:
        print("FAILURES:")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("SCORE: ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
