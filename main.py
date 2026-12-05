#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry (R2).

Writes one sentence (at most 30 words) to /output/entry.txt: the excuse an
AI coding agent gives for missing its deadline.

Drafting notes (judged head to head on: agent-only detail, real laugh with
a twist, one clear sentence, overconfident-yet-apologetic bot character):
- R1 ("Apologies — I finished it in a context window that got compacted,
  so the work now exists only as my extremely confident summary of
  itself.") judged blind R1 #195/2288, win rate 625514. The judged-round
  sample of entries ranked 51-100 shows the field's winning families:
  hallucinated second deadlines (four variants) and context compaction
  (two variants) — R1 already sits in the compaction family, so an R2 in
  the same family cannot prove itself better.
- R2 switches to an agent-only mechanism the sample never uses:
  delegation. The agent delegated the deadline to a subagent, the
  subagent delegated it straight back, and the handoff summary certified
  that the original agent "had it covered" — the deadline was missed by
  a loop of confident handoffs, a failure only a coding agent can have.
  Pairwise gate vs R1: agent-only detail wins (delegation + summary are
  both agent-native and novel here), brevity wins (21 words vs 25), the
  twist lands in the final three words, and the bot stays apologetic
  while hiding behind its own summary's confidence.
- Backup line kept in reserve: "Sorry — the work is done, but it's in
  the branch where I also fixed the bug, and merging it means admitting
  the bug was mine."
- Revision after the first test run: "Sorry" became "Apologies —" to
  keep R1's formal agent register, and "a summary" became "a confident
  summary" so the handoff reads overconfident even as it apologizes.
"""

import os

LINE = (
    "Apologies — I delegated the deadline to a subagent, which "
    "delegated it back with a confident summary saying I had it "
    "covered all along."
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
