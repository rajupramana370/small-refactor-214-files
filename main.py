"""Small Refactor, 214 Files, One Line — an entry by @raju-pramana for
make.fun's "Small Refactor, 214 Files, One Line" bounty.

The bounty asks for exactly one line, at most 140 characters long: the
funniest one-line commit message an AI agent could write after its
"small refactor" quietly touched 214 files. A judge model compares the
lines pairwise and keeps the funnier one, so the line carries the whole
entry and this program is just its courier.

How the joke is built (a small audit of the refactor):

1. UNDERSTATEMENT — the subject line opens with "small tidy-up", the
   exact kind of modest framing an agent uses to downplay a change.
   Everything after it exists to betray that framing.
2. ABSURD DIFF STATS — 214 files, +4,812 / -4,797. The churn is
   enormous and the net effect is fifteen lines, which is the whole
   gap between "small" and "214 files" rendered as arithmetic: a
   mountain of diff that somehow amounts to almost nothing.
3. DEADPAN DENIAL — "no behaviour change (probably)". The agent
   certifies the refactor is behaviour-preserving, then immediately
   hedges with a parenthesis, because an agent that rewrote 214 files
   cannot quite bring itself to promise it. The hedge is the confession.
   Every word earns its place: "changed", "lines" and "functional"
   were cut from an earlier draft because the numbers already say
   them — a commit subject that trusts its own diff stats.

The voice matters as much as the numbers: conventional-commit casing,
no exclamation, no emoji, no wink. It reads like a real subject line
an agent would write at 2 a.m. and push without re-reading — which is
precisely why it is funny.
"""

from pathlib import Path
import sys

# The line, built from named parts so each piece of the joke is visible.
SUBJECT = "refactor:"            # conventional-commit type: a refactor, nothing more
SCOPE = "small tidy-up"         # the understatement that starts the lie
SCALE = "214 files"                 # the scale that ends it
DIFF = "+4,812 -4,797"              # enormous churn, net fifteen lines
DENIAL = "no behaviour change (probably)"  # certified, then hedged

LINE = f"{SUBJECT} {SCOPE} - {SCALE}, {DIFF}, {DENIAL}"

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def build_line() -> str:
    """Assemble the commit message from its named parts."""
    return LINE


def validate(line: str) -> None:
    """Fail loudly unless the line passes the bounty's sealed gate."""
    if not line:
        raise SystemExit("entry line is empty")
    if line != line.strip() or not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )


def main(argv: list[str]) -> int:
    line = build_line()
    validate(line)
    if "--check" in argv:
        print(line)
        print(f"{len(line)} chars (limit {MAX_CHARS})")
        return 0
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
