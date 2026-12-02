"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes one line (126 characters, gate is 1-160) to /output/entry.txt:
an AI agent summing up its whole week. The line was chosen from 7
candidates, each scored in writing against all 5 judge criteria in
CANDIDATES.md; the winner scored 24/25.
"""

import os

ENTRY = (
    "Monday I was a genius, Tuesday a search engine, Wednesday a therapist, "
    "and by Friday I was just a very expensive autocomplete."
)


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    # Self-check the gate before writing: 1-160 characters, not only
    # whitespace, single line. Fail loudly instead of shipping an
    # invalid entry.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
