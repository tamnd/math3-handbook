"""S1, Chapter 5, fig:cars-story. A car park with ten places. 3 cars are in it, and 4 more cars come in from the road.

Method: the car park is a ten frame of parking places; 3 cars fill the first places, 4 cars wait on the road at equal steps; both groups are checked, and 7 places are filled after they park.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

IN, COME = 3, 4
W, H = 1.75, 1.25


ALT = ("A car park with ten places in two rows of five. Three cars stand in the first three places of the top row. "
       "Four more cars wait on the road below, and an arrow points from the road into the car park.")


@figure("s1-cars-story", alt=ALT)
def tikz(_canvas) -> str:
    o = f"\\fill[accent!8] (0,0) rectangle {pt(5 * W, 2 * H)};\n"
    for i in range(6):
        o += f"\\draw[ink,{LINE}] {pt(i * W, 0)} -- {pt(i * W, 2 * H)};\n"
    o += f"\\draw[ink,{LINE}] (0,{f(2 * H)}) -- {pt(5 * W, 2 * H)};\n"
    o += f"\\draw[ink,{THIN},dash pattern=on 3pt off 2pt] (0,{f(H)}) -- {pt(5 * W, H)};\n"
    parked = [((k % 5 + 0.5) * W, H + 0.45 - (k // 5) * H) for k in range(IN)]
    check_count("cars in the car park", len(parked), IN)
    for x, y in parked:
        o += car(x, y, 1.25)
    o += f"\\fill[muted!25] (-0.3,-1.9) rectangle {pt(5 * W + 0.3, -0.5)};\n"
    road = [(1.1 + k * 2.1, -1.25) for k in range(COME)]
    check_count("cars on the road", len(road), COME)
    for x, y in road:
        o += car(x, y, 1.25)
    o += arrow(4.5 * W, -0.4, 4.5 * W, 0.7, "accent", "1.6pt")
    check_count("places filled after parking", IN + COME, 7)
    return scaled(o, SCALE)
