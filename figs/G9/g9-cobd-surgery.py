"""G9, Chapter 8, fig:cobd-surgery. Two surgeries on surfaces, before and after.

(a) lambda = 1: two discs around p and q go away, and a tube comes in. (b) lambda = 2: a band around the circle C goes away, and two
discs come in. The program checks the Euler characteristic of the parts: -2 for (a) and +2 for (b), so each undoes the other one.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CHI = {"disc": 1, "tube": 0}
assert CHI["tube"] - 2 * CHI["disc"] == -2 and 2 * CHI["disc"] - CHI["tube"] == 2

P, Q, Y = 0.95, 2.35, 0.42         # the centres of the discs in the patch
RX, RY = 0.27, 0.13
SHIFT = 4.35


def ellipse(cx, cy, rx, ry, a0=0.0, a1=360.0, n=49):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)


PATCH = np.array([(0.0, 0.0), (2.85, 0.0), (3.35, 1.15), (0.5, 1.15)])
MID, OUT, INN = (P + Q) / 2, (Q - P) / 2 + RX, (Q - P) / 2 - RX
UP = 1.12
assert np.allclose([MID - OUT, MID - INN, MID + INN, MID + OUT], [P - RX, P + RX, Q - RX, Q + RX])

ALT = ("Two panels, each with a surface before and after a surgery and an arrow between them. On the left, two discs around points p and "
       "q in a flat piece are replaced by a bent tube that joins the two holes. On the right, a band around the circle C of a tube is "
       "replaced by two caps, and the tube is cut into two pieces.")


@figure("g9-cobd-surgery", size=(FULL, 1.5), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def surgery(a, b):
    for dx in (0, SHIFT):
        a.path(PATCH + (dx, 0), color="series1", width=0.9, closed=True, fill="series1!12!white")
    for x, name in ((P, "p"), (Q, "q")):
        a.path(ellipse(x, Y, RX, RY), color="series2", width=0.9, closed=True, fill="series2!28!white")
        a.point((x, Y), r=1.4)
        a.label((x, Y + RY), name, pos="above", gap=1.5, size="small")
    a.arrow((3.5, 0.55), (4.2, 0.55), color="muted", width=0.9)
    arch = np.concatenate([ellipse(MID, Y, OUT, OUT * UP, 0, 180), ellipse(P, Y, RX, RY, 180, 360),
                           ellipse(MID, Y, INN, INN * UP, 180, 0), ellipse(Q, Y, RX, RY, 180, 360)]) + (SHIFT, 0)
    a.path(arch, color="series2", width=0.9, closed=True, fill="series2!28!white")
    top = [Y + INN * UP, Y + OUT * UP]
    ring = ellipse(MID + SHIFT, sum(top) / 2, 0.10, (top[1] - top[0]) / 2, 90, 270)
    a.path(ring, color="series2", width=0.7)
    a.label((MID + SHIFT, top[1]), r"D^1 \times S^1", pos="above", color="series2", gap=3)
    a.label((0.72, 1.15), r"S^0 \times D^2", pos="above right", color="series2", gap=3)

    r, w = 0.52, 3.0
    lo, hi = 1.15, 1.85
    b.path([(0, -r), (w, -r), (w, r), (0, r)], color=None, closed=True, fill="series1!12!white")
    band = np.concatenate([ellipse(hi, 0, 0.13, r, -90, -270), ellipse(lo, 0, 0.13, r, 90, 270)])
    b.path(band, color=None, closed=True, fill="series2!28!white")
    for y in (-r, r):
        b.segment((0, y), (w, y), color="series1", width=0.9)
    for x in (lo, hi):
        b.path(ellipse(x, 0, 0.13, r, 90, 270), color="series2", width=0.7)
    b.path(ellipse(1.5, 0, 0.13, r, 90, 270), color="ink", width=1.2)
    b.path(ellipse(1.5, 0, 0.13, r, -90, 90), color="ink", width=0.5, dash="dashed")
    b.label((1.5, r), "C", pos="above", gap=3)
    b.arrow((w + 0.3, 0), (w + 1.0, 0), color="muted", width=0.9)
    x0 = w + 1.3
    cap = 0.42
    lo2, hi2 = x0 + 0.95, x0 + 2.25
    b.path([(x0, -r), (lo2, -r), (lo2, r), (x0, r)], color=None, closed=True, fill="series1!12!white")
    b.path([(x0 + 3.2, -r), (x0 + 3.2, r), *ellipse(hi2, 0, 0.13, r, 90, 270)], color=None, closed=True, fill="series1!12!white")
    one = np.concatenate([ellipse(lo2, 0, cap, r, -90, 90), ellipse(lo2, 0, 0.13, r, 90, 270)])
    two = np.concatenate([ellipse(hi2, 0, cap, r, 90, 270), ellipse(hi2, 0, 0.13, r, 270, 90)])
    for shape in (one, two):
        b.path(shape, color="series2", width=0.9, closed=True, fill="series2!28!white")
    for y in (-r, r):
        b.segment((x0, y), (lo2, y), color="series1", width=0.9)
        b.segment((hi2, y), (x0 + 3.2, y), color="series1", width=0.9)
    b.label(((lo2 + hi2) / 2, r), r"D^2 \times S^0", pos="above", color="series2", gap=3)
    b.label((lo, -r), r"S^1 \times D^1", pos="below right", color="series2", gap=3)
    for x in (0, w, x0, x0 + 3.2):       # the open ends of the tubes
        end = x in (w, x0 + 3.2)
        b.path(ellipse(x, 0, 0.13, r), color="series1", width=0.9, closed=True, fill="series1!28!white" if end else "series1!12!white")
