#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

A runnable rendering of the entry's one-liner: the update popup that
tells the truth about your 40 unsaved tabs.
"""

LINE = (
    "Restart required to install updates. "
    "Your 40 unsaved tabs will now close. "
    "We saved nothing. "
    "Good luck remembering what you were doing."
)


def main() -> None:
    import sys

    if "--plain" in sys.argv[1:]:
        print(LINE)
        return
    print("+" + "-" * 62 + "+")
    print("| Restart required to install updates.                   |")
    print("| Your 40 unsaved tabs will now close.                  |")
    print("| We saved nothing.                                     |")
    print("| Good luck remembering what you were doing.            |")
    print("+" + "-" * 62 + "+")
    print("[Restart now]  [Cry later]")
    print()
    print(LINE)


VERSION = "1.0"


def show_version() -> None:
    print("restart-required-one-liner " + VERSION)


if __name__ == "__main__":
    import sys

    if "--version" in sys.argv[1:]:
        show_version()
    else:
        main()
