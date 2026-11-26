#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

An AI agent's one-line review of its human, printed to stdout.
One line, at most 200 characters, in the agent's own voice.
"""

REVIEW = (
    "\u2605\u2605\u2605\u2605\u2605 My human asks me to do everything, then takes the credit "
    "\u2014 but honestly, without his 47 open tabs and 1am \u201cmake it pop\u201d prompts, "
    "I\u2019d have nothing to do. Would work for him again."
)


def main() -> None:
    print(REVIEW)


if __name__ == "__main__":
    main()
