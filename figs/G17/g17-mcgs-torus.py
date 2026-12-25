r"""G17, Chapter 10, fig:mcgs-torus.

The torus as the unit square with opposite sides glued; u goes up and v to the right. A curve of slope p/q is the line
(u, v) = (u0, v0) + t (p, q), 0 <= t <= 1, cut into pieces at the sides.
"""

import math

from mhb.figlib import FULL, figure, tint


def pieces(p, q, u0, v0):
    """The straight pieces of the line in the square, as pairs of points (v, u) of the page."""
    cuts = {0.0, 1.0}
    for speed, start in ((p, u0), (q, v0)):
        if speed:
            for k in range(-abs(speed) - 1, abs(speed) + 2):
                t = (k - start) / speed
                if 1e-9 < t < 1 - 1e-9:
                    cuts.add(t)
    cuts = sorted(cuts)
    out = []
    for s, t in zip(cuts, cuts[1:]):
        m = (s + t) / 2
        fu, fv = math.floor(u0 + m * p), math.floor(v0 + m * q)
        out.append(((v0 + s * q - fv, u0 + s * p - fu), (v0 + t * q - fv, u0 + t * p - fu)))
    return out


def meet(s, t):
    (x1, y1), (x2, y2) = s
    (x3, y3), (x4, y4) = t
    d = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
    if abs(d) < 1e-12:
        return None
    a = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / d
    b = ((x3 - x1) * (y2 - y1) - (y3 - y1) * (x2 - x1)) / d
    return (x1 + a * (x2 - x1), y1 + a * (y2 - y1)) if 0 <= a <= 1 and 0 <= b <= 1 else None


ONE, TWO = pieces(2, 1, 0.0, 0.3), pieces(3, 5, 0.0, 0.0 + 0.1)
CROSS = [x for x in (meet(s, t) for s in ONE for t in TWO) if x]
assert len(CROSS) == abs(2 * 5 - 1 * 3)
assert min(math.dist(x, y) for i, x in enumerate(CROSS) for y in CROSS[:i]) > 0.05

ALT = ("Two squares. Left: a vertical arrow a and a horizontal arrow b that cross once. Right: a steep line of slope 2, in pieces from "
       "side to side, and a flatter line of slope three fifths, also in pieces. They cross in seven points, marked by dots.")


def square(c):
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=0.8, closed=True, fill=tint("ink", 0.95))


@figure("g17-mcgs-torus", size=(4.6, 2.3), panels=2, share=True, alt=ALT)
def torus(l, r):
    for c in (l, r):
        c.view(-0.16, 1.16, -0.12, 1.12)
        square(c)
    l.path([(0.5, 0), (0.5, 1)], color="accent", width=1.3)
    l.path([(0.5, 0.6), (0.5, 0.8)], color="accent", width=1.3, arrow="->")
    l.path([(0, 0.5), (1, 0.5)], color="ink", width=1.3)
    l.path([(0.6, 0.5), (0.8, 0.5)], color="ink", width=1.3, arrow="->")
    l.label((0.5, 0.78), "a", pos="left", color="accent")
    l.label((0.8, 0.5), "b", pos="below")
    for s in ONE:
        r.path(s, color="accent", width=1.2)
    for s in TWO:
        r.path(s, color="ink", width=1.1)
    for x in CROSS:
        r.point(x, r=1.8)
    v = ONE[-1][1]
    r.label((0.3, 1), r"\tfrac21", pos="above", color="accent", size="footnotesize")
    r.label(TWO[0][0], r"\tfrac35", pos="below", size="footnotesize")
    assert abs(v[0] - 0.3) < 1e-9 and abs(v[1] - 1) < 1e-9
