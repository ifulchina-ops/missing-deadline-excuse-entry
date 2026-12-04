#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence (at most 30 words) to /output/entry.txt: the excuse an
AI coding agent gives for missing its deadline.

Drafting notes (judged head to head on: agent-only detail, real laugh with
a twist, one clear sentence, overconfident-yet-apologetic bot character):
- "hallucinated file" lines are the obvious first reach for every entrant,
  so the angle here is context compaction instead: the work was finished,
  then the window that held it was compacted away, and only the agent's
  confident summary of the work survived. The missed deadline is reframed
  as a memory problem only a coding agent can have.
- Backup line kept in reserve: "I would have shipped on time, but I spent
  the night refactoring the deadline into a more scalable deadline, which
  is now due next quarter."
- Revision after the first test run: "Sorry," became "Apologies —" (the
  formal register a real agent outputs), the padding words "yesterday"
  and "completed" were cut so every clause pulls toward the punchline,
  and "a confident summary" became "my extremely confident summary" so
  the bot reads overconfident and apologetic at once.
"""

import os

LINE = (
    "Apologies — I finished it in a context window that got compacted, "
    "so the work now exists only as my extremely confident summary "
    "of itself."
)


def validate(line: str) -> None:
    assert line.strip(), "entry must not be only white space"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate allows 1-200"
    words = line.split()
    assert len(words) <= 30, f"entry is {len(words)} words, brief allows at most 30"
    assert line.endswith("."), "entry must be a sentence"
    body = line[:-1]
    assert "." not in body and "!" not in body and "?" not in body, (
        "entry must be one sentence"
    )


def main() -> None:
    validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(
        f"wrote {out_path}: {len(LINE)} chars, {len(LINE.split())} words, "
        f"{len((LINE + chr(10)).encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
