"""One-Shot TypeScript Prompt Formula.

Writes the final prompt entry to $MAKEFUN_OUTPUT_DIR/entry.txt,
reads it back, and verifies the 1-1000 UTF-8 character gate.
Standard library only.
"""

import os
import sys

ENTRY = "You are a senior TypeScript engineer. Build [APP] with [FEATURES] in one pass. Non-negotiable rules: tsconfig strict:true; no any, no unknown casts, no @ts-ignore, no @ts-expect-error, no escape hatches of any kind. Type every public function end to end, inputs and outputs. Every failure is a typed Result<T, AppError>: handle every error path, never swallow an error, never write an empty catch. Write unit tests for every branch plus one integration test per user flow; coverage gate 90% lines and branches. Before you call it shipped, run the gate: tsc --noEmit, eslint, prettier --check, then npm test - all four must pass green. If anything fails, fix the code, never weaken a rule, and rerun the whole gate from the top. Print a SHIP CHECKLIST: tests passed with counts, build clean, lint clean, every error path covered. Only when every box is checked may you write the word shipped. Swap [APP], [FEATURES], [COVERAGE=90], [MODE=strict|prototype] for any project."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    # Byte-level check: the file on disk must be exactly the entry's UTF-8 bytes.
    with open(entry_path, "rb") as fh:
        raw = fh.read()
    if raw != ENTRY.encode("utf-8"):
        print("error: file bytes differ from entry", file=sys.stderr)
        return 1

    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1

    chars = len(written)
    if not 1 <= chars <= 1000:
        print(f"error: entry is {chars} characters, outside 1-1000", file=sys.stderr)
        return 1

    print(f"entry written: {entry_path} ({chars} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
