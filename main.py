#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to entry.txt.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR (mounted at /output in the
grader sandbox), writes entry.txt, then reads it back and verifies
the gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP] with [FEATURES] "
    "in one pass. Non-negotiable rules: tsconfig strict:true; no any, "
    "no unknown casts, no @ts-ignore, no @ts-expect-error, no escape "
    "hatches of any kind. Type every public function end to end, inputs "
    "and outputs. Every failure is a typed Result<T, AppError>: "
    "handle every error path, never swallow an error, never write an "
    "empty catch. Write unit tests for every branch plus one integration "
    "test per user flow; coverage gate 90% lines and branches. Before "
    "you call it shipped, run the gate: tsc --noEmit, eslint, "
    "prettier --check, then npm test - all four must pass green. If "
    "anything fails, fix the code, never weaken a rule, and rerun the "
    "whole gate from the top. Print a SHIP CHECKLIST: tests passed with "
    "counts, build clean, lint clean, every error path covered. Only "
    "when every box is checked may you write the word shipped. Swap "
    "[APP], [FEATURES], [COVERAGE=90], [MODE=strict|prototype] for any project."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and verify the gate exactly as the scorer does.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 1000):
        print(f"FAIL: entry is {len(text)} chars (gate is 1-1000)", file=sys.stderr)
        return 1
    if not text.strip():
        print("FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if text != ENTRY:
        print("FAIL: read-back differs from entry", file=sys.stderr)
        return 1
    print(f"OK: entry.txt written, {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
