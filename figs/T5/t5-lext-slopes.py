"""T5, Chapter 5, fig:lext-slopes. The Newton polygon of x^5 + x^4 + x^3 + 2x + 16 over Q_2, and its three factors.

The program computes the hull, the residual polynomial modulo 2 of each side, and checks that each of these has no
root in F_2 or degree 1. So each side gives one irreducible factor, with e from the slope and f from the degree.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure, tint

G = [16, 2, 0, 1, 1, 1]


def order(n):
    k = 0
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k


def hull(points):
    out = []
    for c in points:
        while len(out) >= 2:
            a, b = out[-2], out[-1]
            if (b[1] - a[1]) * (c[0] - a[0]) < (c[1] - a[1]) * (b[0] - a[0]):
                break
            out.pop()
        out.append(c)
    return out


POINTS = [(i, order(a)) for i, a in enumerate(G) if a]
VERTICES = hull(POINTS)
assert VERTICES == [(0, 4), (1, 1), (3, 0), (5, 0)]
ROWS = []
for (i, v), (j, w) in zip(VERTICES, VERTICES[1:]):
    d = gcd(v - w, j - i)
    h, e = (v - w) // d, (j - i) // d
    r = [int(G[i + k * e] != 0 and order(G[i + k * e]) == v - k * h) for k in range(d + 1)]
    assert r[0] == r[-1] == 1 and (d == 1 or (d == 2 and sum(r) % 2 == 1))
    ROWS.append((Fraction(w - v, j - i), j - i, e, d))
assert ROWS == [(-3, 1, 1, 1), (Fraction(-1, 2), 2, 2, 1), (0, 2, 1, 2)]
TEXT = {Fraction(-3): "-3", Fraction(-1, 2): r"-\frac12", Fraction(0): "0"}

ALT = ("Left, a line with corners at (0, 4), (1, 1), (3, 0) and (5, 0), and the point (4, 0) on its last side. Its three "
       "sides have the numbers 1, 2 and 3. Right, a table: side 1 has slope -3, length 1, e = 1, f = 1. Side 2 has "
       "slope -1/2, length 2, e = 2, f = 1. Side 3 has slope 0, length 2, e = 1, f = 2.")


@figure("t5-lext-slopes", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.7, 11.9, -0.85, 4.95)
    c.polygon([(0, 4.4)] + VERTICES + [(5, 4.4)], color=None, fill=tint("accent", 0.88))
    c.axes(0, 5.5, 0, 4.4, xlabel="i", ylabel="v(a_i)", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4])
    c.polyline(VERTICES, color="accent", width=1.8)
    for p in POINTS:
        c.point(p, color="accent" if p in VERTICES else "ink", r=2.6)
    for n, (x, y) in enumerate(((0.72, 2.75), (2.1, 0.95), (4.4, 0.45)), 1):
        c.label((x, y), rf"\mathbf{{{n}}}", pos="center", size="footnotesize")
    xs = [7.0, 8.2, 9.4, 10.5, 11.4]
    for x, name in zip(xs, (r"\text{side}", r"\text{slope}", r"\text{length}", "e", "f")):
        c.label((x, 3.75), name, pos="center", size="footnotesize", color="muted")
    c.segment((6.5, 3.3), (11.8, 3.3), color="ink", width=0.7)
    for n, (s, l, e, f) in enumerate(ROWS):
        y = 2.7 - 1.0 * n
        for x, name in zip(xs, (rf"\mathbf{{{n + 1}}}", TEXT[Fraction(s)], str(l), str(e), str(f))):
            c.label((x, y), name, pos="center", size="footnotesize")
        if n < 2:
            c.segment((6.5, y - 0.5), (11.8, y - 0.5), color="light", width=0.5)
