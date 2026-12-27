#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

The entry is one sentence of at most 240 characters: the small lie
told every morning to get through the day, with no explanation and
no second sentence. This program writes that sentence, and nothing
else, to /output/entry.txt for the make.fun judge.

The line is built in three beats so the lie lands in one breath:
the reassurance spoken out loud, the morning ritual it belongs to,
and the small piece of evidence that gives it away.
"""

import os

# Beat one: the lie itself, said to the plant so it sounds kinder
# than saying it to yourself.
REASSURANCE = "You're not dying, you're just dramatic before water"

# Beat two: where and when the lie is told, every single morning.
RITUAL = "I tell the basil on the windowsill every morning"

# Beat three: the remembered detail that proves it is a lie.
EVIDENCE = "though three leaves have already gone black"

SENTENCE = f"{REASSURANCE}, {RITUAL}, {EVIDENCE}."


def check(sentence):
    """Refuse to ship anything but one short, complete sentence."""
    assert 1 <= len(sentence) <= 240, len(sentence)
    assert sentence == sentence.strip()
    assert "\n" not in sentence
    assert sentence.endswith(".")
    # One sentence only: the final full stop is the only one.
    assert sentence.count(".") == 1, sentence
    assert "!" not in sentence and "?" not in sentence
    # The concrete morning details the line depends on.
    for detail in ("basil", "windowsill", "every morning",
                   "three leaves", "gone black"):
        assert detail in sentence, detail
    return sentence


def main():
    sentence = check(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    words = len(sentence.split())
    print(f"wrote {len(sentence)} characters ({words} words) to {path}")
    print(sentence)


if __name__ == "__main__":
    main()
