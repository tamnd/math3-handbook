"""A10, Chapter 6, fig:grco-cyclic. The maps s - 1 and N on Z[C_6], as coefficients at the corners of a hexagon.

The program checks by exact linear algebra that the kernel of each map is the image of the other one.
"""

from fractions import Fraction
from math import cos, pi, sin

from mhb.figlib import FULL, figure

n = 6
diff = [[(i == (j + 1) % n) - (i == j) for j in range(n)] for i in range(n)]      # column j is s^(j+1) - s^j
norm = [[1] * n for _ in range(n)]


def rank(m):
    m, r = [[Fraction(x) for x in row] for row in m], 0
    for col in range(n):
        p = next((i for i in range(r, n) if m[i][col]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(n):
            if i != r:
                f = m[i][col] / m[r][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


for a, b in ((diff, norm), (norm, diff)):
    assert all(sum(a[i][k] * b[k][j] for k in range(n)) == 0 for i in range(n) for j in range(n))
assert rank(diff) == n - 1 and rank(norm) == 1

ALT = ("Two hexagons with the powers of s from 1 to s to the fifth at the corners. Left: arrows run around the hexagon "
       "from each corner to the next. The arrow from 1 to s is colored, with minus 1 at the corner 1 and plus 1 at the "
       "corner s, and s minus 1 is written in the middle. Right: all six corners are colored and have plus 1, and N is "
       "written in the middle.")


def at(ox, k, r):
    t = (90 - 60 * k) * pi / 180
    return ox + r * cos(t), r * sin(t)


@figure("a10-grco-cyclic", size=(FULL, 2.3), alt=ALT)
def cyclic(c):
    R = 1.75
    names = ["1", "s", "s^2", "s^3", "s^4", "s^5"]
    for ox, m, mid in ((0.0, diff, "s - 1"), (6.4, norm, "N")):
        for k in range(n):
            (x0, y0), (x1, y1) = at(ox, k, R), at(ox, k + 1, R)
            if mid == "N":
                c.segment((x0, y0), (x1, y1), color="light", width=0.8)
            else:
                c.arrow((x0 + 0.07 * (x1 - x0), y0 + 0.07 * (y1 - y0)), (x0 + 0.93 * (x1 - x0), y0 + 0.93 * (y1 - y0)),
                        color="accent" if k == 0 else "muted", width=1.0 if k == 0 else 0.6)
        for k in range(n):
            v = m[k][0]                                                          # the image of the corner 1
            c.point(at(ox, k, R), names[k], pos=90 - 60 * k, r=2.2, color="accent" if v else "ink", lcolor="ink")
            if v:
                c.label(at(ox, k, R - 0.45), f"{v:+d}", pos="center", color="accent", size="footnotesize")
        c.label((ox, 0), mid, pos="center")
