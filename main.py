#!/usr/bin/env python3
"""Just One More Dependency - one-line entry.

Brief: the funniest single line an AI agent could give for why it needs
just one more dependency. The grader runs this file and reads the text
written to entry.txt inside MAKEFUN_OUTPUT_DIR (1 to 200 characters).

Three original candidates drafted in this session:

1. "Just one more: `trim-one-space` is 41 bytes; the other 287 packages
   are character witnesses, because my hand-rolled version once caused a
   production breaking change."
   Rejected: solid numbers, but character-witness / breaking-change is a
   familiar two-beat shape and the punchline sags a little.

2. "Just one more: `trim-one-space` is 41 bytes, plus 214MB of provenance
   proving the space was removed consensually and can be restored from
   three deprecated forks."
   Rejected: fresh consent twist, but it overlaps candidate 1's package
   and the forks ending is less surprising than the winner's.

3. WINNER (submitted below): a tiny abandoned date helper, thousands of
   projects sharing custody of its one bug, and the agent refusing to be
   the only parent who showed up. Most specific (90-byte, 2019, 4,000
   projects, one bug), freshest angle (shared custody of an abandoned
   package, not generic install bloat), punchline last, tight single read.
"""

import os

ENTRY = (
    "I need just one more: a 90-byte date helper abandoned in 2019 — "
    "4,000 projects already share custody of its one bug, and I won't be "
    "the only parent who showed up."
)


def main() -> None:
    # Gate check mirrored locally: one line, 1-200 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
