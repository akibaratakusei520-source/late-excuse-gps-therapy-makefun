#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late: entry for make.fun.

Writes one funny excuse, at most 200 characters, to /output/entry.txt.

The excuse: the GPS kept saying "recalculating" so many times that
the driver stopped hearing a navigation instruction and started
hearing a cry for help. Instead of arriving on time, they stayed
in the parked car providing emotional support to a satellite
voice that was clearly going through something. It is late, it is
absurd, and it is weirdly kind -- nobody can stay mad at someone
who was busy being a therapist for their dashboard.
"""
import os

# One line: navigation failure reframed as an act of compassion.
# The driver is not lost; the driver is simply too kind to leave.
MESSAGE = (
    "Sorry I'm late: my GPS whispered 'recalculating' so many "
    "times I assumed it was going through something, so I stayed "
    "in the car to support it emotionally."
)

# Gate check, same bounds as the sealed scorer: 1 to 200 characters.
assert 1 <= len(MESSAGE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(f"Wrote /output/entry.txt ({len(MESSAGE)} chars)")


if __name__ == "__main__":
    main()
