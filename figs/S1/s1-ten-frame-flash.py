"""Chapter 2 game: three ten-frame cards, for 4, 8 and 6."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    o = ""
    for k, n in enumerate((4, 8, 6)):
        x = k * 3.6
        o += f"\\fill[white,draw=ink,{LINE},rounded corners=6pt] {pt(x - 0.3, -0.3)} rectangle {pt(x + 3.0, 1.7)};\n"
        o += ten_frame(x, 0, n, 0, cell=0.54)
    return o
