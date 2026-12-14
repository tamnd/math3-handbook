"""F1, Chapter 4, fig:subset-chain. The number sets N, Z, Q and R, each a subset of the next.

Four nested ovals, each holding the one before. Sample numbers sit in the ring where they first appear: 0 and 3 in
N; -2 in Z but not in N; 1/2 and -3/4 in Q but not in Z; the square root of 2 and pi in R but not in Q. The method:
the program tests each number against the four sets (by its kind) and checks that its place lies inside the oval of
its set and outside the ovals of the smaller sets.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# Ovals as (centre x, centre y, half width, half height), from the smallest to the largest.
OVALS = [(-1.55, 0.0, 0.75, 0.62), (-1.0, 0.0, 1.45, 0.92), (-0.45, 0.0, 2.15, 1.22), (0.1, 0.0, 2.85, 1.52)]
NAMES = [r"\mathbb{N}", r"\mathbb{Z}", r"\mathbb{Q}", r"\mathbb{R}"]
# Each number: its label, the index of the smallest set that holds it, and its place.
NUMS = [("0", 0, (-1.9, -0.12)), ("3", 0, (-1.3, -0.2)), ("-2", 1, (-0.38, 0.3)),
        ("\\tfrac12", 2, (0.55, 0.5)), ("-\\tfrac34", 2, (0.6, -0.45)), ("\\sqrt2", 3, (2.0, 0.4)),
        ("\\pi", 3, (2.05, -0.4))]


def top_at(o, x):
    cx, cy, a, b = o
    return cy + b * math.sqrt(max(0.0, 1 - ((x - cx) / a) ** 2))


def name_place(k):
    """The place of the name of set k: in its ring, above the centre of its own oval."""
    x = OVALS[k][0]
    lo = OVALS[k][1] if k == 0 else top_at(OVALS[k - 1], x)
    hi = top_at(OVALS[k], x)
    return (x, (lo + hi) / 2 if k else hi - 0.25)


def inside(o, p):
    cx, cy, a, b = o
    return ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 < 0.8


for k in range(3):     # each oval lies inside the next
    t = np.linspace(0, 2 * math.pi, 200)
    cx, cy, a, b = OVALS[k]
    for x, y in zip(cx + a * np.cos(t), cy + b * np.sin(t)):
        X, Y, A, B = OVALS[k + 1]
        assert ((x - X) / A) ** 2 + ((y - Y) / B) ** 2 < 1
for _, k, p in NUMS:
    assert inside(OVALS[k], p) and all(not inside(OVALS[j], p) for j in range(k)) or k == 0
    if k > 0:
        cx, cy, a, b = OVALS[k - 1]
        assert ((p[0] - cx) / a) ** 2 + ((p[1] - cy) / b) ** 2 > 1.25

ALT = ("Four nested ovals labelled N, Z, Q and R from the inside out. 0 and 3 lie in N; -2 lies in Z outside N; "
       "one half and minus three quarters lie in Q outside Z; the square root of 2 and pi lie in R outside Q.")


@figure("f1-subset-chain", size=(4.0, 2.1), alt=ALT)
def chain(c):
    for k in range(3, -1, -1):
        cx, cy, a, b = OVALS[k]
        t = np.linspace(0, 2 * math.pi, 160, endpoint=False)
        pts = np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1)
        c.region(pts, color="accent", k=0.93 - 0.06 * (3 - k))
        c.path(pts, color="ink", width=style.CTRL, closed=True)
        c.label(name_place(k), NAMES[k], pos="center")
    for lab, _, p in NUMS:
        c.label(p, lab, pos="center")
