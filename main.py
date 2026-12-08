#!/usr/bin/env python3
"""Emit the one-shot TypeScript prompt formula to /output/entry.txt.

Standard library only. The formula below is written out verbatim so a
developer can hand it straight to an AI coding agent.
"""

import os
import sys

PROMPT_FORMULA = (
    "ROLE: senior TypeScript engineer. Build [APP] with [STACK] in one pass. "
    "CONSTRAINTS: strict mode on; no any, no @ts-ignore, no non-null "
    "assertion; every function fully typed; every failure handled with typed "
    "errors, never a silent catch; no dead code. STRUCTURE: [MODULES], one "
    "responsibility each. TESTS: unit-test every public function incl. edge "
    "cases (vitest). VERIFY: run npm run build, npm run lint, npm test \u2014 "
    "all must pass with zero errors; paste the full terminal output as proof "
    "before calling it shipped. If any gate fails, fix and re-run all three; "
    "never ship partial work. VARIANT: for a bugfix, skip STRUCTURE and keep "
    "VERIFY.\n"
)


def run() -> int:
    size = len(PROMPT_FORMULA)
    if size < 1 or size > 1000 or not PROMPT_FORMULA.strip():
        print(f"formula rejected: {size} characters, outside the 1-1000 gate",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as out:
        out.write(PROMPT_FORMULA)
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(run())
