"""G16, Chapter 3, fig:hflw-cutoff. The extension of the translation of a disc to a flow with compact support.

The cutoff chi depends on the distance rho to the segment from 0 to 3 on the axis p = 0: it is 1 for rho <= 1.25 and 0
for rho >= 1.9. (a) The moving disc and the two curves. (b) Levels of H = 3 chi p. They are computed in polar
coordinates at the two ends. The program asserts that H is constant on them and that the levels are straight where
chi = 1.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R1, R2 = 1.25, 1.9


def step(s):
    if s <= 0:
        return 0.0
    if s >= 1:
        return 1.0
    a, b = math.exp(-1 / s), math.exp(-1 / (1 - s))
    return a / (a + b)


def rho(z):
    return math.hypot(z[0] - min(max(z[0], 0.0), 3.0), z[1])


def H(z):
    return 3 * step((R2 - rho(z)) / (R2 - R1)) * z[1]


def g(r):
    return r * step((R2 - r) / (R2 - R1))


GRID = np.linspace(R1, R2, 6501)
TOP = float(GRID[np.argmax([g(r) for r in GRID])])       # g grows to TOP and then falls


def solve(v, inner):
    a, b = (0.0, TOP) if inner else (R2, TOP)             # g(a) <= v <= g(b)
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if g(m) < v else (a, m)
    return (a + b) / 2


def level(c):
    """The closed level H = 3c with c > 0, clockwise: right along the inner side, back along the outer side."""
    lo = math.asin(c / g(TOP))
    s = np.linspace(0, 1, 160)
    al = lo + (math.pi / 2 - lo) * (1 - s) ** 2           # from pi/2 to lo, with small steps at lo
    inner = [(solve(c / math.sin(x), True), x) for x in al]
    outer = [(solve(c / math.sin(x), False), x) for x in al[::-1]]
    half = [(r * math.cos(x), r * math.sin(x)) for r, x in inner + outer]
    right = [(3 + x, y) for x, y in half]
    left = [(-x, y) for x, y in half[::-1]]
    return np.array(right + left)


VALUES = (0.2, 0.45, 0.7, 0.95, 1.2)
CURVES = {c: level(c) for c in VALUES}
for c, p in CURVES.items():
    assert np.allclose([H(z) for z in p], 3 * c, atol=1e-7)
    assert all(math.isclose(z[1], c, abs_tol=1e-9) for z in p if rho(z) < R1 - 1e-9)

ALT = ("Two panels. Left, a light region with the shape of a long rounded box, a dashed curve of the same shape "
       "inside it, and three overlapping circles in a row inside the dashed curve. The first circle is shaded and "
       "labeled K, and an arrow goes from its center to the center of the last. Right, the same picture with blue "
       "closed curves in the upper half and in the lower half. In the middle they are horizontal lines with "
       "arrowheads to the right, and near the upper and the lower edge they have arrowheads to the left.")


def stadium(r, n=80):
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    return [(3 + r * math.cos(x), r * math.sin(x)) for x in t] + [(-r * math.cos(x), -r * math.sin(x)) for x in t]


@figure("g16-hflw-cutoff", size=(5.3, 1.95), panels=2, alt=ALT)
def cutoff(a, b):
    for c in (a, b):
        c.view(-2.05, 5.05, -2.05, 2.05)
        c.region(stadium(R2), color="series1", k=0.9, edge="muted", width=0.7)
        c.path(stadium(R1), color="muted", width=0.8, dash="dashed", closed=True)
        c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 121)], color="series2", k=0.7)
        c.circle((0, 0), 1, color="series2", width=1.1)
        c.circle((1.5, 0), 1, color="series2", width=1.1)
        c.circle((3, 0), 1, color="series2", width=1.1)
    a.arrow((0, 0), (3, 0), color="ink", width=1.1)
    a.point((0, 0))
    a.label((-0.35, 0.35), "K", pos="center")
    for p in CURVES.values():
        for s in (1, -1):
            b.path(p * [1, s], color="series1", width=0.9, closed=True)
    for c in (0.2, 0.7, 1.2):
        out = solve(c, False)
        for s in (1, -1):
            b.arrow((1.45, s * c), (1.75, s * c), color="series1", width=1.0)
            if c < 1.2:
                b.arrow((1.6, s * out), (1.4, s * out), color="series1", width=1.0)
    a.caption = "the moving disc and the cutoff"
    b.caption = r"levels of $3\chi p$"
