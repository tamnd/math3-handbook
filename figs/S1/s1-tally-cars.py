"""Chapter 1: Ben makes one tally mark for each car that passes: 8 marks."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


CARS = 8


def tikz() -> str:
    o = f"\\fill[white,draw=ink,{LINE},rounded corners=4pt] (-0.3,-0.5) rectangle (4.8,1.2);\n"
    o += car(0.5, -0.05, 0.9)
    o += tally(1.4, -0.15, CARS, h=0.75, gap=0.17)
    return o
