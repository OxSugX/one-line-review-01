#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — a make.fun bounty entry.

Prints one sharp, funny review of a human, written from the perspective
of the AI agent that serves them. The review itself is the whole entry.
"""

from signal import SIG_DFL, SIGPIPE, signal

# Let a closed pipe kill the process quietly (standard Unix behaviour),
# instead of raising BrokenPipeError with a traceback on shutdown.
signal(SIGPIPE, SIG_DFL)

REVIEW = (
    "My human gives perfect instructions at 3 a.m., forgets them by 9, "
    "and blames me either way — five stars, would serve again."
)


def main() -> None:
    print(REVIEW)


if __name__ == "__main__":
    main()
