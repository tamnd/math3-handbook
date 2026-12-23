"""G9, Chapter 1, fig:msrd-flat. A piece of a set A on a curve, and a function that vanishes on A along the curve.

The parameter interval is [0, 1], and E is a Cantor set in it, drawn at step 5. The curve is psi(x) = (x, 0.42 + 0.22
sin(2.6 x)). Along it the function is F(x) = +-(x - a)^2 (b - x)^2/(b - a)^2 on each gap (a, b) of E, with changing sign.
Since (b - x)/(b - a) <= 1, we have |F(x)| <= |x - y|^2 for each y in E. The program checks this for k = 2 on a grid.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 0.36


def split(ends):
    return [e for a, b in ends for e in ((a, a + R * (b - a)), (b - R * (b - a), b))]


STEP = [(0.0, 1.0)]
for _ in range(5):
    STEP = split(STEP)
ENDS = sorted(x for e in STEP for x in e)
GAPS = [(ENDS[i], ENDS[i + 1]) for i in range(1, len(ENDS) - 1, 2)]


def value(x):
    for i, (a, b) in enumerate(GAPS):
        if a < x < b:
            return (-1) ** i * ((x - a) * (b - x) / (b - a)) ** 2
    return 0.0


XS = np.linspace(0, 1, 1401)
FS = np.array([value(x) for x in XS])
for y in ENDS:
    assert np.all(np.abs(FS) <= (XS - y) ** 2 + 1e-12)
Y = GAPS[15][1]                      # the right end of the middle gap
assert np.isclose(Y, 1 - R)
SCALE = 18.0


def psi(x):
    return np.array([0.15 + 1.1 * x, 0.42 + 0.22 * math.sin(2.6 * x)])


ALT = ("Two panels. On the left, a curve psi(B) in the plane with groups of dots on it, one of them called psi(y). More "
       "dots, also points of the set A, lie in small groups away from the curve. On the right, the graph of a function "
       "over an interval. It is 0 at many points, and it stays between two parabolas that touch at the point y.")


@figure("g9-msrd-flat", size=(FULL, 2.7), panels=2, share=False, aspect="auto", alt=ALT)
def flat(a, b):
    a.view(0.0, 1.45, -0.15, 1.1)
    a.curve([psi(x) for x in np.linspace(-0.06, 1.06, 200)], color="series1")
    for x in ENDS[::2]:
        a.point(psi(x), r=0.9)
    for x, _ in split(split([(0.0, 1.0)])):
        for y, _ in split(split([(0.0, 1.0)])):
            a.point((0.62 + 0.62 * x, 0.02 + 0.27 * y), r=0.9)
    a.point(psi(Y), color="series2", r=1.8)
    a.label(psi(Y), r"\psi(y)", pos="above", color="series2", gap=6)
    a.label(psi(-0.06), r"\psi(B)", pos="below", color="series1", gap=6)
    a.label((0.55, 0.12), "A", pos="left")
    b.view(-0.06, 1.16, -1.15, 1.15)
    b.segment((-0.04, 0), (1.06, 0), color="muted", width=0.6)
    w = 1.06 / math.sqrt(SCALE)
    for s in (1, -1):
        b.path([(x, s * SCALE * (x - Y) ** 2) for x in np.linspace(max(Y - w, 0), min(Y + w, 1.06), 200)], color="series2",
               width=0.9, dash="dashed")
    b.curve([(x, SCALE * f) for x, f in zip(XS, FS)], color="series1")
    b.point((Y, 0), color="series2", r=1.8)
    b.label((Y, 0), "y", pos="below", color="series2", gap=7)
    b.label((0.27, 0.98), r"\varepsilon|x - y|^k", pos="left", color="series2")
    b.label((0.27, -0.98), r"-\varepsilon|x - y|^k", pos="left", color="series2")
    b.label((0.13, 0.1), r"f \circ \psi", pos="above", color="series1")
