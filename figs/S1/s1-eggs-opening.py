"""Chapter 2 opening: Ben puts the eggs of the morning in a box with ten places: 6 eggs."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


EGGS = 6


def tikz() -> str:
    o = egg_box(0, 0, EGGS, cell=0.95)
    o += person(6.4, -0.1, 1.5, fill="accent!55") + text(6.4, -0.35, "Ben", sans=True)
    o += bubble(5.4, 2.6, "?", 6.0, 1.75)
    return o
