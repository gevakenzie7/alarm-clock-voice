"""Alarm clock's excuse for not waking its owner, for make.fun.

Mechanism memo (ATM section 14): the brief names the canonical
details itself — snooze buttons, dead batteries, 7 A.M. dread, being
thrown across the room — and wants the clock's own voice with a
sharp twist. This line stacks the brief's own evidence (rang at
7:00, nine snoozes, thrown at the wall, blamed to the boss) and
closes with the sting that reverses the blame: the clock went off,
the owner went back to sleep.

Revision after kit check: line kept at 148 of 200 characters with
the sting last. Added a guard that the clock speaks in first
person, since the brief judges the clock's own excuse, not a
report about the clock.
"""

import os

LINE = (
    "I rang at 7:00 sharp, you snoozed me nine times and threw me "
    "at the wall, then told your boss I never went off — I went "
    "off, you went back to sleep."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character cap"
    assert LINE.startswith("I rang"), "the clock speaks for itself"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
