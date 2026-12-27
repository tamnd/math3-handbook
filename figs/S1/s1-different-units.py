"""S1, Chapter 11, fig:different-units. The same ribbon measured two ways: (a) 8 clips long, (b) 4 straws long.

Method: the ribbon is 8.0 long; the clips are 1.0 long and the straws 2.0 long, so 8 clips and 4 straws fit end to end; the code counts both.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

L = 8.0


ALT = ("The same ribbon drawn twice. Top, (a): 8 paper clips fit under it, end to end. Bottom, (b): 4 straws fit "
       "under it, end to end.")


@figure("s1-different-units", alt=ALT)
def tikz(_canvas) -> str:
    o = ribbon(0, 1.0, L, 0.32)
    n = 0
    while (n + 1) * 1.0 <= L + 1e-9:
        o += clip(n * 1.0 + 0.04, 0.45, 0.92, 0.3)
        n += 1
    check_count("clips", n, 8)
    o += text(-0.3, 0.75, "(a)", anchor="east")
    y = -1.0
    o += ribbon(0, y + 0.55, L, 0.32)
    m = 0
    while (m + 1) * 2.0 <= L + 1e-9:
        x0 = m * 2.0 + 0.03
        o += f"\\filldraw[fill=accent!25,draw=ink,{THIN},rounded corners=1.5pt] {pt(x0, y - 0.14)} rectangle {pt(x0 + 1.94, y + 0.14)};\n"
        o += f"\\draw[accent!60,line width=1.2pt] {pt(x0 + 0.1, y)} -- {pt(x0 + 1.84, y)};\n"
        m += 1
    check_count("straws", m, 4)
    o += text(-0.3, y + 0.25, "(b)", anchor="east")
    return scaled(o, SCALE)
