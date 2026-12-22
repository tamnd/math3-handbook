"""N9, Chapter 4, fig:pgn-spine. Lebesgue's spine in a cut through the axis of the ball of radius 1/2.

w(x) is the integral of t/|x - t e_1| over 0 < t < 1. With x at the axial coordinate s and the distance r from the axis
it is hypot(1-s, r) - hypot(s, r) + s (asinh((1-s)/r) + asinh(s/r)). The program compares this with a sum, checks the
radii 0.064 and 0.0015 of the spine w >= 2 at s = 0.3 and 0.1, and finds the level curves by bisection in r.
"""

import math

from mhb.figlib import WIDE, figure


def w(s, r):
    return math.hypot(1 - s, r) - math.hypot(s, r) + s * (math.asinh((1 - s) / r) + math.asinh(s / r))


for s, r in ((0.3, 0.1), (-0.2, 0.05), (0.1, 0.3)):
    n = 20000
    q = sum((i + 0.5) / n / math.hypot((i + 0.5) / n - s, r) for i in range(n)) / n
    assert abs(q - w(s, r)) < 1e-6


def radius(c, s):
    """The r with w(s, r) = c, or 0 if w(s, r) < c for all r > 0."""
    lo, hi = -300.0, math.log(3.0)
    if w(s, math.exp(lo)) <= c:
        return 0.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if w(s, math.exp(mid)) > c else (lo, mid)
    return math.exp(lo)


assert round(radius(2, 0.3), 3) == 0.064 and round(radius(2, 0.1), 4) == 0.0015
assert w(-1e-6, 1e-9) < 1 and w(-1e-6, 1e-9) > 0.9999


def curve(c, start):
    pts = []
    for i in range(401):
        s = start + (0.5 - start) * (i / 400) ** 2
        r = radius(c, s)
        if math.hypot(s, r) > 0.5:
            break
        pts.append((s, r))
    return pts


# w(-s, 0) = 1 - s log((1 + s)/s) falls below 0.8 at the crossing of the negative axis
lo, hi = 0.0, 0.5
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if 1 - mid * math.log((1 + mid) / mid) > 0.8 else (lo, mid)
CROSS = lo
CURVES = {c: curve(c, 0.0) for c in (1.2, 1.5)}
CURVES[1.0] = curve(1.0, 0.0)
CURVES[0.8] = [(-CROSS, 0.0)] + curve(0.8, -CROSS)[1:]
SPINE = curve(2.0, 0.0)
last = SPINE[-1]
a0 = math.atan2(last[1], last[0])
CAP = [(0.5 * math.cos(a0 * (1 - i / 10)), 0.5 * math.sin(a0 * (1 - i / 10))) for i in range(21)]
SHAPE = SPINE + CAP + [(s, -r) for s, r in reversed(SPINE)]

ALT = ("A disc with a thin dark spine that enters from the right along the axis and ends in a sharp tip at the center. "
       "The level curves for 1, 1.2 and 1.5 surround the spine and all end at its tip. The curve for 0.8 passes "
       "around the tip on the left.")


@figure("n9-pgn-spine", size=(WIDE * 0.9, 3.0), aspect="equal", alt=ALT)
def draw(c):
    c.circle((0, 0), 0.5, color="ink", width=0.9)
    c.region(SHAPE, color="ink", k=0.45)
    c.path(SHAPE, color="ink", width=0.7)
    for v, pts in CURVES.items():
        c.path([(s, -r) for s, r in reversed(pts)] + pts[1:], color="accent", width=0.9)
        e = pts[-1]
        c.label(e, f"{v}", pos=math.degrees(math.atan2(e[1], e[0])), size="scriptsize", color="accent", gap=3)
    c.point((0, 0), color="ink", r=1.3)
    c.label((0, 0), "0", pos="left", size="scriptsize", gap=3)
