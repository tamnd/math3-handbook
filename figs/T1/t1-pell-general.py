"""T1, Chapter 8, fig:pell-general. The two classes of solutions of x^2 - 2 y^2 = 7.

Multiplication by the unit 3 + 2 sqrt(2) moves each solution along the right branch of the hyperbola. The solutions
fall into two classes: the images of 3 + sqrt(2) and the images of 5 + 3 sqrt(2). The program finds all solutions
with |y| <= 60, checks that each one is (3 + sqrt 2) or (5 + 3 sqrt 2) times a power of 3 + 2 sqrt 2 (up to sign),
and checks that 3 + sqrt 2 and 5 + 3 sqrt 2 are the only solutions with sqrt 7 <= x + y sqrt 2 < (3 + 2 sqrt 2) sqrt 7.
"""

import math

from mhb.figlib import WIDE, figure

R2, EPS = math.sqrt(2), 3 + 2 * math.sqrt(2)


def mul(p, q):
    return (p[0] * q[0] + 2 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def orbit(p, lo, hi):
    pts, q = [], p
    for _ in range(4):
        q = mul(q, (3, -2))
    for _ in range(9):
        if lo <= q[1] <= hi:
            pts.append(q)
        q = mul(q, (3, 2))
    return pts


SOLS = {(x, y) for y in range(-60, 61) for x in [math.isqrt(7 + 2 * y * y)] if x * x - 2 * y * y == 7}
A, B = orbit((3, 1), -60, 60), orbit((5, 3), -60, 60)
assert SOLS == set(A) | set(B) and not set(A) & set(B)
WIN = sorted(p for p in SOLS if math.sqrt(7) <= p[0] + p[1] * R2 < EPS * math.sqrt(7))
assert WIN == [(3, 1), (5, 3)]
A, B = orbit((3, 1), -10, 20), orbit((5, 3), -10, 20)
assert A == [(5, -3), (3, 1), (13, 9)] and B == [(13, -9), (3, -1), (5, 3), (27, 19)]

ALT = ("The right branch of the hyperbola x^2 - 2y^2 = 7 for y from -10 to 20. Blue points (5, -3), (3, 1) and "
       "(13, 9) form one class; orange points (13, -9), (3, -1), (5, 3) and (27, 19) form the other. Along the branch "
       "the two colours alternate. The representatives (3, 1) and (5, 3) are drawn larger.")


@figure("t1-pell-general", size=(WIDE, 3.0), alt=ALT)
def plot(c):
    c.view(-1, 31, -11, 21)
    c.axes(0, 29.5, -10.5, 20.5, xlabel="x", ylabel="y", xticks=[10, 20], yticks=[-10, 10, 20], over=0.8)
    ys = [-10.5 + i * 31 / 300 for i in range(301)]
    c.curve([(math.sqrt(7 + 2 * y * y), y) for y in ys if math.sqrt(7 + 2 * y * y) <= 29.5], color="muted",
            width=0.8)
    for pts, col in ((A, "series1"), (B, "series2")):
        for x, y in pts:
            rep = (x, y) in WIN
            c.point((x, y), color=col, r=1.8 if rep else 1.2, label=f"({x}, {y})", pos="right" if y < 15 else "left",
                    size="scriptsize")
    c.label((22, 12), "x^2 - 2y^2 = 7", pos="below right", size="scriptsize", color="muted")
