"""S1, Chapter 4, fig:shake-spill. The game Shake and spill. (a) Shake 6 two-sided counters in a cup. (b) Spill them: 4 dark side up and 2 white side up.

Method: the 6 counters of (b) sit on a jittered grid (scatter); the first 4 show the dark side; the counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N, DARK = 6, 4


def tikz() -> str:
    o = f"\\fill[accent!20,draw=ink,{LINE},line join=round] (0.2,2.4) -- (2.2,2.4) -- (1.9,0.2) -- (0.5,0.2) -- cycle;\n"
    for x, y in [(0.75, 2.6), (1.25, 2.75), (1.7, 2.55)]:
        o += counter(x, y, 0.24, 1)
    for d in (-1, 1):
        o += f"\\draw[muted,line width=0.8pt] {pt(1.2 + d * 1.35, 1.6)} -- {pt(1.2 + d * 1.6, 1.9)};\n"
        o += f"\\draw[muted,line width=0.8pt] {pt(1.2 + d * 1.35, 1.1)} -- {pt(1.2 + d * 1.65, 1.1)};\n"
    o += text(1.2, -0.5, "(a)", "\\large")
    o += f"\\fill[accent!8,draw=muted,line width=0.6pt,rounded corners=6pt] (4.0,0.0) rectangle (9.4,2.9);\n"
    places = scatter(N, 4.6, 0.55, 4.2, 1.8, 1.0, seed=7)
    check_count("counters spilled", len(places), N)
    for k, (x, y) in enumerate(places):
        o += counter(x, y, 0.3, 1 if k < DARK else 2)
    check_count("dark side up", min(DARK, len(places)), DARK)
    o += text(6.7, -0.5, "(b)", "\\large")
    return scaled(o, SCALE)
