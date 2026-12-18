"""One Line: The Funniest Excuse for Being Late to Work.

Task: one line, at most 160 characters, the funniest excuse for being
late to work, judged two at a time. Gate: /output/entry.txt 1-500 chars.
"""

import os

TITLE = "I went to the office we left in March"
GATE = 160

CANDIDATES = [
    # Winner: sayable to a boss, he was early to the wrong building,
    # the sting (we moved out in March) lands last, no traffic/alarm
    # cliche, one crisp sentence.
    "Sorry, I followed my calendar invite to the office we moved out of in March.",
    # Runner-up: negotiating with the alarm is vivid, but snooze
    # excuses are the recycled shape this brief invites everyone to use.
    "My alarm worked perfectly; I negotiated with it like a hostage and lost.",
    # Third: GPS reroute is specific, but traffic-tech excuses are common.
    "Sorry, my GPS rerouted me past my childhood home and Mum made breakfast.",
]

LINE = CANDIDATES[0]


def validate(line: str) -> None:
    # Revision after a local run: guard the say-it-out-loud shape too
    # (apology first, the March sting last).
    assert line.startswith("Sorry,"), "open with the apology"
    assert line.endswith("in March."), "punchline must land last"
    for cand in CANDIDATES:
        assert len(cand) <= GATE, "a draft busts the 160-char cap"
        assert "\n" not in cand, "must be one line"
    assert line.count(".") == 1 and line.endswith("."), "one sentence"
    assert line == line.strip() and line, "no padding"
    assert len(line) <= int(GATE * 0.6), "humor: keep under 60% of cap"
    assert 25 <= len(TITLE) <= 45, "title must be 25-45 chars"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{TITLE} | {len(LINE)}/{GATE} chars: {LINE}")


if __name__ == "__main__":
    main()
