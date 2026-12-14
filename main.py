"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Prints exactly one line (151 characters): the alarm clock's excuse, in its
own voice — a 7:00 scream, a 7:09 snooze, a 7:18 throw, and a workers'
comp claim clocking it out before the boss has to do the waking.
"""

LINE = (
    "At 7:00 I screamed, at 7:09 you snoozed, at 7:18 you threw me at "
    "the wall — so I filed for workers' comp, clocked out, and let your "
    "boss do the waking."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
