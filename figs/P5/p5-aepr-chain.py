"""P5, Chapter 4, fig:aepr-chain. A chain with two states, and the chain of its pairs of neighbours.

The arrows of both panels come from the transition matrix. The program checks that the chances at the arrows that leave
a box have the sum 1, and that the stationary law of the pairs is pi(x) P(x, y).
"""

import math

from mhb.figlib import FULL, figure, tint

P = {("0", "0"): 0.9, ("0", "1"): 0.1, ("1", "0"): 0.4, ("1", "1"): 0.6}
PI = {"0": 0.8, "1": 0.2}
PAIRS = {(x + y, y + z): P[y, z] for x in "01" for y in "01" for z in "01"}
for u in ("00", "01", "10", "11"):
    assert abs(sum(v for (a, _), v in PAIRS.items() if a == u) - 1) < 1e-12
    inflow = sum(PI[a[0]] * P[a[0], a[1]] * v for (a, b), v in PAIRS.items() if b == u)
    assert abs(inflow - PI[u[0]] * P[u[0], u[1]]) < 1e-12

R = 0.42                                                     # the radius of a state
ONE = {"0": (0.0, 1.1), "1": (2.6, 1.1)}
TWO = {"00": (0.0, 1.1), "01": (2.0, 2.2), "10": (2.0, 0.0), "11": (4.0, 1.1)}
SIDE = {"0": 180, "1": 0, "00": 180, "11": 0}                # the direction of a loop, in degrees


def ends(p, q, bend):
    """An arc from the circle at p to the circle at q, to the left of the way for a positive bend, and its middle."""
    (x0, y0), (x1, y1) = p, q
    d = math.hypot(x1 - x0, y1 - y0)
    t, s = ((x1 - x0) / d, (y1 - y0) / d), (-(y1 - y0) / d, (x1 - x0) / d)
    pts = []
    for i in range(41):
        u = i / 40
        w = 4 * bend * u * (1 - u)
        pts.append((x0 + u * d * t[0] + w * s[0], y0 + u * d * t[1] + w * s[1]))
    gap = R + 0.05
    keep = [z for z in pts if math.dist(z, p) >= gap and math.dist(z, q) >= gap]
    return keep, pts[20], math.degrees(math.atan2(s[1], s[0])) + (0 if bend >= 0 else 180)


def graph(c, at, chances):
    for (a, b), v in chances.items():
        words = f"{v:g}"
        if a == b:
            x, y = at[a]
            d = 1 if SIDE[a] == 0 else -1
            m, r = (x + d * (R + 0.22), y), 0.36
            pts = [(m[0] - d * r * math.cos(math.radians(t)), m[1] + r * math.sin(math.radians(t)))
                   for t in range(0, 361, 6)]
            keep = [z for z in pts if math.dist(z, at[a]) >= R + 0.05]
            c.path(keep, color="ink", width=0.8, arrow="->")
            c.label((m[0] + d * r, y), words, pos="right" if d > 0 else "left", size="footnotesize")
        else:
            keep, mid, angle = ends(at[a], at[b], 0.22 if (b, a) in chances else 0.0)
            c.path(keep, color="ink", width=0.8, arrow="->")
            c.label(mid, words, pos=angle, size="footnotesize")
    for name, p in at.items():
        c.circle(p, R, color="ink", width=0.9, fill=tint("accent", 0.85))
        c.label(p, name, pos="center")


ALT = ("Two panels with circles and arrows. Left: the circles 0 and 1. A loop at 0 has the number 0.9 and a loop at 1 "
       "has 0.6. The arrow from 0 to 1 has 0.1, and the arrow from 1 to 0 has 0.4. Right: the circles 00 at the left, "
       "01 at the top, 10 at the bottom and 11 at the right. Loops at 00 with 0.9 and at 11 with 0.6. Arrows: 00 to 01 "
       "with 0.1, 01 to 11 with 0.6, 11 to 10 with 0.4, 10 to 00 with 0.9, 01 to 10 with 0.4 and 10 to 01 with 0.1.")


@figure("p5-aepr-chain", size=(FULL, 1.9), panels=2, alt=ALT)
def chain(a, b):
    graph(a, ONE, P)
    graph(b, TWO, PAIRS)
    a.caption, b.caption = "letters", "pairs of neighbours"
