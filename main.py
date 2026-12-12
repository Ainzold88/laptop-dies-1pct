#!/usr/bin/env python3
"""The funniest one-line thing a laptop said before dying.

A laptop at 1% battery, screen flickering, says goodbye to its 47 open
tabs — especially 'untitled (1)' — and admits it never saved the document.
"""

import os

ENTRY = "Goodbye. Tell my 47 open tabs I loved them — especially 'untitled (1)'. I never did save the document."
# Two beats in one line: the farewell to the tabs, then the confession about
# the unsaved document — the second punch lands on the same specific detail.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
