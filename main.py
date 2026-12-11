"""The funniest one-line thing a laptop says before dying at 1% battery.

Writes the entry to /output/entry.txt (one line, 1-120 chars, English).

Why this line works: it says goodbye not to its owner but to its 47 open
tabs — and singles out the one titled 'untitled (1)', the tab nobody ever
named but the laptop loved anyway. Panicked, dramatic, and unmistakably a
laptop's voice, not a generic human one.
"""
import os

ENTRY = "Goodbye. Tell my 47 open tabs I loved them \u2014 especially the one titled 'untitled (1)'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
