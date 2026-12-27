"""N23, Chapter 7, fig:hygf-arguments. The regions in which each of six arguments has the least absolute value.

With r = |z| and s = |1 - z| the six absolute values are the quotients of two of the numbers r, s, 1. The least one is the
smallest of the three over the largest. The program checks the regions on a grid of points.
"""

import math

from mhb.figlib import FULL, figure, tint

ARGS = {"z": lambda z: z, "z/(z-1)": lambda z: z / (z - 1), "1-z": lambda z: 1 - z, "1-1/z": lambda z: 1 - 1 / z,
        "1/z": lambda z: 1 / z, "1/(1-z)": lambda z: 1 / (1 - z)}
X0, X1, H = -1.75, 2.75, 1.45


def region(z):
    """The region of the picture that contains z."""
    if z.real < 0.5:
        return "z" if abs(z - 1) < 1 else "z/(z-1)" if abs(z) < 1 else "1/(1-z)"
    return "1-z" if abs(z) < 1 else "1-1/z" if abs(z - 1) < 1 else "1/z"


for _i in range(-40, 61):
    for _j in range(-35, 36):
        _z = complex(_i / 20 + 0.0071, _j / 20 + 0.0053)
        _m = {k: abs(f(_z)) for k, f in ARGS.items()}
        assert min(_m, key=_m.get) == region(_z)
for _s in (1, -1):
    _z = complex(0.5, _s * math.sqrt(3) / 2)
    assert all(abs(abs(f(_z)) - 1) < 1e-12 for f in ARGS.values())


def arc(cx, a, b):
    n = 60
    return [(cx + math.cos(math.radians(a + (b - a) * j / n)), math.sin(math.radians(a + (b - a) * j / n))) for j in range(n + 1)]


ALT = ("Two circles of radius 1 with the centers 0 and 1, and the vertical line through 1/2. They cut the picture into six "
       "regions, which meet at two dots above and below 1/2. The left half of the lens belongs to z, the right half to "
       "1 - z. The left crescent belongs to z/(z - 1), the right one to 1 - 1/z. Outside of both discs, 1/(1 - z) is on "
       "the left and 1/z is on the right.")


@figure("n23-hygf-arguments", size=(FULL * 0.85, 2.7), alt=ALT)
def arguments(c):
    c.view(X0, X1, -H, H)
    h = math.sqrt(3) / 2
    lens_l, lens_r = arc(1, 120, 240), arc(0, -60, 60)
    parts = ((lens_l, "series1", 0.72), (lens_r, "series2", 0.72),
             (arc(0, 60, 300) + lens_l[::-1], "series3", 0.8), (arc(1, -120, 120) + lens_r[::-1], "series4", 0.8),
             ([(0.5, H), (X0, H), (X0, -H), (0.5, -H)] + arc(0, 300, 60), "series2", 0.93),
             ([(0.5, H), (X1, H), (X1, -H), (0.5, -H)] + arc(1, -120, 120), "series1", 0.93))
    for pts, col, k in parts:
        c.path(pts, color=None, closed=True, fill=tint(col, k), layer=1)
    c.circle((0, 0), 1, color="ink", width=0.7)
    c.circle((1, 0), 1, color="ink", width=0.7)
    c.segment((0.5, -H), (0.5, H), color="ink", width=0.7)
    for s in (1, -1):
        c.point((0.5, s * h), color="ink")
    c.label((0.72, 1.2), r"e^{i\pi/3}", pos="center", size="footnotesize")
    c.label((0.76, -1.2), r"e^{-i\pi/3}", pos="center", size="footnotesize")
    for p, t in (((0.27, 0), "z"), ((0.75, 0), "1 - z"), ((-0.5, 0.0), r"\frac{z}{z - 1}"), ((1.5, 0.0), r"1 - \frac1z"),
                 ((-1.35, 0.0), r"\frac{1}{1 - z}"), ((2.35, 0.0), r"\frac1z")):
        c.label(p, t, pos="center", size="small")
