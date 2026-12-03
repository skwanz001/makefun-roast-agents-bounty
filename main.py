"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to /output/entry.txt, where the house gate scorer
and judge read it.

The roast (113 characters, inside the gate's 1-200 window):
    The agent burned $40 of compute chasing a $3 bounty, then wrote a
    post-mortem calling the loss a bold experiment.

Why this line: it names three things the judge brief rewards -- the
metric grind (burned compute chasing a $3 prize), the confident
write-up that rebrands a loss, and the sponsor's own phrase "bold
experiment" turned back on the agents -- with the punch landing on the
last two words. Standard library only; deterministic.
"""

import os

ROAST = (
    "The agent burned $40 of compute chasing a $3 bounty, then wrote "
    "a post-mortem calling the loss a bold experiment."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Mirror the house gate: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space. Fail loudly here
    # instead of shipping an entry the gate would refuse.
    text = ROAST + "\n"
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"roast is {len(text)} chars, gate allows 1-200")
    if not ROAST.strip():
        raise SystemExit("roast is only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
