"""Entry for make.fun "The Router's Alibi".

One funny line, 108 characters, in the voice of a WiFi router explaining
why it dropped the connection at exactly the wrong moment (playbook
device 6 — quoted dialogue fragment; winner of a 6-candidate pairwise
tournament, see routers-alibi-candidates.md). Chosen device: playbook
device 6 — quoted dialogue fragment (a breakup line as the router's
excuse for dropping the connection). Writes the line to
/output/entry.txt with no trailing newline.
"""

import os

LINE = (
    '"I need space," I whispered, and cut you off mid-proposal '
    "\u2014 I just wasn't ready for that kind of commitment."
)


def verify_entry() -> None:
    # Enforce the bounty gate ourselves: 1-140 chars, one line, not blank.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"


def main() -> None:
    verify_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
