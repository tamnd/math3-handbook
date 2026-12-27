"""S1, milestone check, fig:s1-mile-measure. A ribbon and a row of paper clips under it, end to end from the same start: the ribbon is 7 clips long.

Method: the clips are 1.0 long and clip k starts at k * 1.0; the code counts the clips that fit under the ribbon of length 7.0.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

L = 7.0
CLIP = 1.0


ALT = ("A ribbon between two dashed lines, and under it 7 paper clips that touch each other from one end of the "
       "ribbon to the other.")


@figure("s1-mile-measure", alt=ALT)
def tikz(_canvas) -> str:
    o = ribbon(0, 0.75, L, 0.4)
    n = 0
    while (n + 1) * CLIP <= L + 1e-9:
        o += clip(n * CLIP + 0.04, 0.0, CLIP - 0.08, 0.32)
        n += 1
    check_count("clips under the ribbon", n, 7)
    o += f"\\draw[muted,{THIN},dash pattern=on 3pt off 2pt] {pt(0, 1.2)} -- {pt(0, -0.4)};\n"
    o += f"\\draw[muted,{THIN},dash pattern=on 3pt off 2pt] {pt(L, 1.2)} -- {pt(L, -0.4)};\n"
    return scaled(o, SCALE)
