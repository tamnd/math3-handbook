"""N23, Chapter 6, fig:sdpt-landscape. Level lines of Re(e^z - z) = e^a cos b - a near the saddle point 0.

For |b| < pi/2 the function of a is convex with the minimum 1 + ln cos b at a = -ln cos b. So a level L above the
minimum has two values of a, and the program finds them by bisection. It checks the path a = ln(b/sin b): there
Im f = 0, and Re f decreases with |b|.
"""

import math

from mhb.figlib import FULL, figure, tint

A, B = 1.75, 1.45


def level(a, b):
    return math.exp(a) * math.cos(b) - a


def solve(b, lev, side):
    """The solution a of level(a, b) = lev on the left (side = -1) or the right (side = 1) of the minimum."""
    lo = -math.log(math.cos(b))
    if level(lo, b) >= lev:
        return lo
    hi = lo + side
    while level(hi, b) < lev:
        hi += side
    for _ in range(60):
        mid = (lo + hi) / 2
        if level(mid, b) < lev:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def steep(b):
    return math.log(b / math.sin(b)) if b else 0.0


for _k in range(1, 145):
    _b = _k / 100
    assert abs(math.exp(steep(_b)) * math.sin(_b) - _b) < 1e-14
    assert level(steep(_b), _b) < level(steep(_b - 0.01), _b - 0.01)
    assert solve(_b, 1, -1) < steep(_b) < solve(_b, 1, 1)

BS = [-B + 2 * B * k / 500 for k in range(501)]


def branch(lev, side, bs):
    pts = [(solve(b, lev, side), b) for b in bs]
    return [p for p in pts if abs(p[0]) <= A + 0.12]


ALT = ("A rectangle with thin level lines around a saddle point in its center. Two thick lines cross there at a right angle. "
       "The shaded sectors between them are above and below the center. A curve with two arrows leaves "
       "the center up and down inside the shaded sectors and bends slowly to the right. The levels 0.6 and 0.8 are written in "
       "the upper sector and 1.3 and 1.7 on the right.")


@figure("n23-sdpt-landscape", size=(FULL * 0.72, 3.2), alt=ALT)
def landscape(c):
    c.view(-A, A, -B, B)
    up = [b for b in BS if b >= 0]
    for s in (1, -1):
        side = [(max(-A, solve(b, 1, -1)), s * b) for b in up]
        other = [(min(A, solve(b, 1, 1)), s * b) for b in up]
        c.path(side + other[::-1], color=None, closed=True, fill=tint("series1", 0.82), layer=1)
    for lev in (1.15, 1.3, 1.5, 1.7, 2.0):
        for side in (-1, 1):
            c.path(branch(lev, side, BS), color="muted", width=0.6)
    for lev in (0.2, 0.4, 0.6, 0.8, 0.9):
        b0 = math.acos(math.exp(lev - 1))
        bs = [b0 + (B - b0) * (k / 80) ** 2 for k in range(81)]
        pts = branch(lev, -1, bs[::-1]) + branch(lev, 1, bs)
        for s in (1, -1):
            c.path([(a, s * b) for a, b in pts], color="muted", width=0.6)
    for s in (1, -1):
        c.path(branch(1, -1, [-s * b for b in up[::-1]]) + branch(1, 1, [s * b for b in up]), color="ink", width=1.4)
        c.path([(steep(b), s * b) for b in up if b <= 1.38], color="series2", width=1.6, arrow="->")
    c.point((0, 0), color="ink", r=2.0)
    for lev in (0.6, 0.8):
        c.label((-0.17, math.acos((lev - 0.17) * math.exp(0.17))), str(lev), pos="center", size="scriptsize", halo=True)
    for lev in (1.3, 1.7):
        c.label((solve(0, lev, 1), 0), str(lev), pos="center", size="scriptsize", halo=True)
    c.label((0, 0), "0", pos="left", size="footnotesize", gap=8)
