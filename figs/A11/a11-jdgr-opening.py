"""A11, Chapter 3, fig:jdgr-opening. The powers of u = 1 + E_12 in characteristic 3 and in characteristic 0.

The program computes the powers u^m as 2 x 2 integer matrices. It checks that u^m = 1 + m E_12 for m from -3 to 6.
Modulo 3 it checks that 1, u, u^2 are pairwise different and that u^3 = 1, so the left panel is a cycle of three
points. Over the integers it checks that the entries m of u^m are pairwise different, so the right panel shows
different points of the line.
"""

import math

from mhb.figlib import FULL, figure


def mul(a, b, p=None):
    c = [[sum(a[i][l] * b[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
    if p:
        c = [[x % p for x in row] for row in c]
    return c


U = [[1, 1], [0, 1]]
UINV = [[1, -1], [0, 1]]
ONE = [[1, 0], [0, 1]]


def power(m, p=None):
    g = ONE
    for _ in range(abs(m)):
        g = mul(g, U if m > 0 else UINV, p)
    return g


for m in range(-3, 7):
    assert power(m) == [[1, m], [0, 1]]
    assert power(m, 3) == [[1, m % 3], [0, 1]]
CYCLE = [power(m, 3) for m in range(3)]
assert CYCLE[0] != CYCLE[1] and CYCLE[1] != CYCLE[2] and CYCLE[0] != CYCLE[2]
assert power(3, 3) == ONE
MS = list(range(-2, 4))
assert len({power(m)[0][1] for m in MS}) == len(MS)

ALT = ("Two panels. Left, under the words char k = 3: three dots on a circle, labelled 1, u and u squared, with "
       "arrows from 1 to u, from u to u squared and from u squared back to 1. Right, under the words char k = 0: "
       "a horizontal line labelled G_a with six coloured dots at the integers from -2 to 3, labelled u^m by "
       "the entry m, and the formula u^m = 1 + m E_12 above the line.")

R = 0.75
ANG = [90, -30, 210]
X0 = 2.0


def on_circle(a, r=R):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


@figure("a11-jdgr-opening", size=(FULL * 0.8, 1.9), alt=ALT)
def opening(c):
    names = ["1", "u", "u^2"]
    where = ["above", "below right", "below left"]
    for a, name, pos in zip(ANG, names, where):
        c.point(on_circle(a), r=2.0, color="accent")
        c.label(on_circle(a), name, pos=pos, gap=4)
    for i in range(3):
        a0, a1 = ANG[i], ANG[(i + 1) % 3]
        if a1 > a0:
            a1 -= 360
        c.arc((0, 0), R, a1 + 14, a0 - 14, color="muted", width=0.7, arrow="<-")
    c.text((0, -1.2), r"$\operatorname{char} k = 3$", pos="center", size="footnotesize")
    c.segment((X0 - 0.3, 0), (X0 + 5.3, 0), color="ink", width=0.6)
    for m in MS:
        x = X0 + 0.8 * (m + 2) + 0.5
        c.point((x, 0), r=2.0, color="accent")
        c.label((x, 0), str(m), pos="below", gap=4, size="footnotesize")
    c.label((X0 + 5.3, 0), r"\mathbb{G}_a", pos="right", gap=4)
    c.label((X0 + 2.5, 0.45), r"u^m = 1 + mE_{12}", pos="center", size="footnotesize")
    c.text((X0 + 2.5, -1.2), r"$\operatorname{char} k = 0$", pos="center", size="footnotesize")
