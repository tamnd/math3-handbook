"""S1, Chapter 11, fig:measure-clips. (a) A pencil 6 clips long: the clips touch, end to end. (b) The same pencil with gaps between the clips: only 4 clips.

Method: the clips are 1.0 long; in (a) clip k starts at k * 1.0, and in (b) at k * 1.55; the code counts the clips that fit along the pencil in each panel.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

L = 6.0
CLIP = 1.0


ALT = ("The same pencil drawn twice, with paper clips under it, between two dashed lines at its ends. Top, (a): 6 "
       "clips touch each other from end to end. Bottom, (b): 4 clips with gaps between them.")


@figure("s1-measure-clips", alt=ALT)
def tikz(_canvas) -> str:
    o = pencil(0, 0.6, L, 0.4) + pencil(7.0, 0.6, L * 0.0 + 6.0, 0.4) if False else ""
    o += pencil(0.12, 0.7, L - 0.12, 0.4)
    n = 0
    while (n + 1) * CLIP <= L + 1e-9:
        o += clip(n * CLIP + 0.04, 0.0, CLIP - 0.08, 0.32)
        n += 1
    check_count("clips without gaps", n, 6)
    o += text(-0.3, 0.7, "(a)", anchor="east")
    y = -1.55
    o += pencil(0.12, y + 0.7, L - 0.12, 0.4)
    m = 0
    while m * 1.55 + CLIP <= L + 1e-9:
        o += clip(m * 1.55 + 0.04, y, CLIP - 0.08, 0.32)
        m += 1
    check_count("clips with gaps", m, 4)
    o += text(-0.3, y + 0.7, "(b)", anchor="east")
    o += f"\\draw[muted,{THIN},dash pattern=on 3pt off 2pt] {pt(0, 1.05)} -- {pt(0, y - 0.3)};\n"
    o += f"\\draw[muted,{THIN},dash pattern=on 3pt off 2pt] {pt(L, 1.05)} -- {pt(L, y - 0.3)};\n"
    return scaled(o, SCALE)
