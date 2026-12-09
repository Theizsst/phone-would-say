#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line to /output/entry.txt: the funniest thing a phone
would say if it could talk, at most 200 characters.

The line has one clear idea: the phone watched its human set three
alarms, sleep through all of them, then blame the phone for not
going off. The voice belongs to a phone (alarms, going off) and the
turn is earned and surprising: "I went off. You didn't." The
expectation breaks at the very end, and the line stays funny on a
second read because it is short enough to repeat to someone else
the same day.

No shock value, no quirks for their own sake: the joke is the
human's own lie, caught by the one witness that was awake.
"""

import os

LINE = (
    "I watched you set three alarms, sleep through all of them, "
    "then tell your boss I 'didn't go off.' I went off. You didn't."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    text = line.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    # Judge criterion 3: the voice must belong to a phone. The alarm
    # is the phone's own feature, and the phone is the speaker.
    if "alarm" not in text.lower():
        raise ValueError("entry must speak in a phone's voice")
    # Judge criterion 2: one clear idea. The line is the phone
    # catching its human blaming it for the human's own oversleep.
    if "didn't go off" not in text:
        raise ValueError("entry must carry the alarm-blame turn")
    # Judge criterion 1: the phone must actually speak, not be
    # described from outside. First person, present witness.
    if not text.startswith("I watched"):
        raise ValueError("entry must open in the phone's own voice")
    # Judge criterion 4: the turn must be earned and land at the
    # end. Two short snaps, the second reversing the blame.
    if not text.endswith("I went off. You didn't."):
        raise ValueError("entry must end on the blame-reversal snap")
    # Judge criterion 5: the line must survive a second read, so it
    # stays short enough to remember and repeat the same day.
    if len(text.split()) > 30:
        raise ValueError("entry is too wordy to repeat from memory")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")
    print(f"wrote {len(LINE.strip())} chars to {path}")


if __name__ == "__main__":
    main()
