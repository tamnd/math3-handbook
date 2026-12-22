"""C8, Chapter 3, fig:varp-opening. Three wires from the origin to (pi, 2) and the bead on each after 0.4 s and 0.8 s.

The bead starts at rest and slides without friction, g = 9.81. The time to the parameter u of a wire is the integral
of |c'(u)|/sqrt(2 g y(u)). The substitution u = w^2 for the line, and the cycloid's own parameter, make it finite.
The program asserts the full times: 1.18904 s on the line, 1.02848 s on the arc with the center (R, 0), R = 2.20742,
and 1.00303 s = pi/sqrt(g) on the cycloid. On the line the bead is at g sin(slope) t^2/2, and on the cycloid the
parameter grows at the constant rate sqrt(g/r); both are compared with the integrals.
"""

import math

from varpkit import G, bisect, cycloid, down

from mhb.figlib import figure, style

A, B = math.pi, 2.0
R = (A * A + B * B) / (2 * A)
PH = math.acos(1 - A / R)
assert abs(R - 2.20742) < 5e-6


def line(w):
    return A * w * w, B * w * w


def arc(w):
    p = PH * w * w
    return R * (1 - math.cos(p)), R * math.sin(p)


def cyc(w):
    return cycloid(1.0, math.pi * w)


def time(c, w1, n=2000):
    """The time to the parameter w1, by the midpoint rule with chords of c for |c'|."""
    h, s = w1 / n, 0.0
    for i in range(n):
        p, q, m = c(i * h), c((i + 1) * h), c((i + 0.5) * h)
        s += math.dist(p, q) / math.sqrt(2 * G * m[1])
    return s


TIMES = [time(c, 1.0) for c in (line, arc, cyc)]
for got, want in zip(TIMES, (1.18904, 1.02848, 1.00303)):
    assert abs(got - want) < 1e-5
BEADS = {c: [c(bisect(lambda w: time(c, w, 400) - t, 0.05, 1.0)) for t in (0.4, 0.8)] for c in (line, arc, cyc)}
for t, p, q in zip((0.4, 0.8), BEADS[line], BEADS[cyc]):
    s = G * B / math.hypot(A, B) * t * t / 2
    assert math.dist(p, (s * A / math.hypot(A, B), s * B / math.hypot(A, B))) < 1e-4
    assert math.dist(q, cycloid(1.0, math.sqrt(G) * t)) < 1e-4

ALT = ("Three wires go down from the origin on the upper left to a common point on the lower right: a straight line, "
       "below it a cycloid that ends horizontally, and lowest an arc of a circle. Two dots on each wire show the "
       "bead after 0.4 and 0.8 seconds. At both times the bead on the straight line is far behind the other two.")


@figure("c8-varp-opening", size=(5.0, 3.1), alt=ALT)
def opening(c):
    c.arrow((0, 0), (3.6, 0), color="ink", width=style.AXIS)
    c.arrow((0, 0), (0, -2.35), color="ink", width=style.AXIS)
    c.label((3.6, 0), "x", pos="right")
    c.label((0, -2.35), "y", pos="below")
    for f, col in ((line, "series1"), (arc, "series2"), (cyc, "series3")):
        c.curve([down(f(k / 200)) for k in range(201)], color=col)
        for p in BEADS[f]:
            c.point(down(p), color=col, r=2.6)
    c.point((0, 0), color="ink", r=1.7)
    c.point((A, -B), r"(\pi, 2)", pos="right", color="ink", r=1.7, size="footnotesize")
    c.text((1.95, -1.17), "line", pos="above right", color="series1", size="footnotesize")
    c.text(down(arc(math.sqrt(0.62))), "circle", pos="above right", color="series2", size="footnotesize", gap=3)
    c.text(down(cyc(0.62)), "cycloid", pos="below left", color="series3", size="footnotesize", gap=3)
