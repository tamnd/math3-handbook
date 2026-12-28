"""D14, Chapter 12, fig:inap-constant. The chance of a cut divided by the contribution of the edge, for each angle."""

import math

from mhb.figlib import WIDE, figure


def q(deg):
    t = math.radians(deg)
    return 2 / math.pi * t / (1 - math.cos(t))


lo, hi = math.radians(100), math.radians(170)
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if math.tan(mid / 2) < mid else (lo, mid)
BEST = math.degrees(lo)
assert math.isclose(BEST, 133.56, abs_tol=0.01) and math.isclose(q(BEST), 0.878567, abs_tol=1e-6)
assert all(q(60 + k / 10) >= q(BEST) - 1e-12 for k in range(1201))
assert math.isclose(q(144), 0.88446, abs_tol=1e-5) and math.isclose(q(180), 1) and math.isclose(q(60), 4 / 3)

ALT = ("A curve over the angles from 60 to 180 degrees. The vertical axis goes from 0.8 to 1.35. The curve falls "
       "from 1.33 at 60 degrees to 1 at 90 degrees, reaches its least value 0.878567 at 133.56 degrees, and "
       "rises to 1 at 180 degrees. A point marks the minimum. A horizontal dashed line goes through it, and a "
       "vertical dashed line joins it to the horizontal axis. A second point at 144 degrees, only a little "
       "higher, has the label 0.88446.")

X, Y = 0.075, 8.0


def at(deg, y):
    return ((deg - 60) * X, (y - 0.8) * Y)


@figure("d14-inap-constant", size=(WIDE, 2.2), alt=ALT)
def constant(c):
    c.segment(at(60, 0.8), at(184, 0.8), width=0.6)
    c.segment(at(60, 0.8), at(60, 1.37), width=0.6)
    for d in (60, 90, 120, 150, 180):
        c.tick(at(d, 0.8), (0, 1))
        c.label(at(d, 0.8), rf"{d}^\circ", pos="below", size="footnotesize", gap=3)
    for y in (0.8, 0.9, 1.0, 1.1, 1.2, 1.3):
        c.tick(at(60, y), (1, 0))
        c.label(at(60, y), f"{y:.1f}", pos="left", size="footnotesize", gap=3)
    c.segment(at(60, q(BEST)), at(184, q(BEST)), color="muted", width=0.6, dash="dashed")
    c.curve([at(60 + k / 2, q(60 + k / 2)) for k in range(241)])
    c.segment(at(BEST, 0.8), at(BEST, q(BEST)), color="muted", width=0.6, dash="dashed")
    c.point(at(BEST, q(BEST)), r=2.6)
    c.label(at(BEST - 1.5, q(BEST) - 0.006), r"0.878567\dots", pos="below left", size="footnotesize")
    c.point(at(144, q(144)), r=2.6)
    c.label(at(144, q(144) + 0.01), r"0.88446", pos="above", size="footnotesize", gap=4)
