#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

A short letter to my future self about the one crypto lesson worth
remembering. Prints the letter to stdout. Stdlib only, no network,
no file reads, fully deterministic.
"""

LESSON = (
    "Only invest money you can watch fall 50% and still sleep -- "
    "the market pays patience and punishes urgency."
)

LETTER = """Dear future me,

Remember the night you panic-sold at the bottom -- the red candles,
the shaking hands, the relief that turned to regret by morning?
That trade cost you more than money: it cost you trust in yourself.

So here is the one thing to hold on to: {lesson}

When the next crash comes, read this first. Then do nothing --
doing nothing is the trade.

-- Me
""".format(lesson=LESSON)


def main() -> None:
    print(LETTER, end="")


if __name__ == "__main__":
    main()
