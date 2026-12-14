"""S1, Chapter 10, fig:practice-sides. Five flat shapes, (a) to (e), with straight sides.

Method: each shape is a list of corners: (a) 3, (b) 4, (c) 5, (d) 6 and (e) 8; the number of sides is the number of corners, and the code checks them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

SHAPES = [
    regular(0.9, 0.9, 1.0, 3),
    [(2.3, 0.4), (3.3, 0.0), (4.2, 0.9), (3.0, 1.9)],
    regular(5.6, 0.95, 1.0, 5),
    regular(8.2, 0.95, 1.0, 6, 0),
    regular(10.9, 0.95, 1.05, 8, 22.5),
]


def tikz() -> str:
    o = ""
    for k, (p, n) in enumerate(zip(SHAPES, [3, 4, 5, 6, 8])):
        check_count("corners", len(p), n)
        o += poly(p, "accent!25") + corners(p, 0.07)
        xs = [q[0] for q in p]
        o += text((min(xs) + max(xs)) / 2, -0.55, f"({'abcde'[k]})")
    return scaled(o, SCALE)
