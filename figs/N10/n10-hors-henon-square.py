"""N10, Chapter 9, fig:hors-henon-square. The Hénon map F(u, w) = (a - u^2 + b w, u) with a = 5 and b = 0.3 on the
square Q = [-R, R]^2 of thm:hors-henon, R = 2.9786. (a) Q and its image F(Q), a band bent like a parabola that
crosses Q in two horizontal strips. (b) The two horizontal strips F(Q) n Q, the two vertical strips F^{-1}(Q) n Q,
and their four crossings, with the 256 points z of Q with F^8(z) = z.

The strips are |w| in [sqrt(a - u - bR), sqrt(a - u + bR)] and |u| in [sqrt(a + bw - R), sqrt(a + bw + R)]. The
program checks these formulas against F and F^{-1} on a grid of 150 x 150 points of Q, that a > (5 + 2 sqrt 5)(1 +
b)^2 / 4 = 4.0020, and that the 256 periodic points, from the contraction of thm:hors-henon, are distinct, lie in
the four crossings and satisfy F^8(z) = z.
"""

import math

from n10hors import henon, henon_inv, orbit, radius, words

from mhb.figlib import FULL, figure, style

A, B = 5.0, 0.3
R = radius(A, B)
F, FI = henon(A, B), henon_inv(A, B)
assert A > (5 + 2 * math.sqrt(5)) * (1 + B) ** 2 / 4 and abs(R - 2.97863) < 1e-5


def inq(p, eps=1e-9):
    return abs(p[0]) <= R + eps and abs(p[1]) <= R + eps


def in_hstrip(p):
    return A - p[0] - B * R <= p[1] ** 2 <= A - p[0] + B * R


def in_vstrip(p):
    return A + B * p[1] - R <= p[0] ** 2 <= A + B * p[1] + R


for i in range(150):
    for j in range(150):
        p = (-R + 2 * R * (i + 0.5) / 150, -R + 2 * R * (j + 0.5) / 150)
        assert inq(FI(p)) == in_hstrip(p)
        assert inq(F(p)) == in_vstrip(p)

PERIODIC = []
for w in words(8):
    u = orbit(A, B, w)
    z = (u[0], u[-1])
    q = z
    for _ in range(8):
        q = F(q)
    assert abs(q[0] - z[0]) < 1e-9 and abs(q[1] - z[1]) < 1e-9
    assert in_hstrip(z) and in_vstrip(z)
    PERIODIC.append(z)
assert min(math.dist(p, q) for i, p in enumerate(PERIODIC) for q in PERIODIC[:i]) > 1e-4


def square(n=200):
    pts = [(-R + 2 * R * t / n, -R) for t in range(n)] + [(R, -R + 2 * R * t / n) for t in range(n)]
    pts += [(R - 2 * R * t / n, R) for t in range(n)] + [(-R, R - 2 * R * t / n) for t in range(n)]
    return pts


IMAGE = [F(p) for p in square()]
SQ = [(-R, -R), (R, -R), (R, R), (-R, R)]
N = 60


def hstrip(sign):
    us = [-R + 2 * R * t / N for t in range(N + 1)]
    return ([(u, sign * math.sqrt(A - u - B * R)) for u in us]
            + [(u, sign * math.sqrt(A - u + B * R)) for u in reversed(us)])


def vstrip(sign):
    ws = [-R + 2 * R * t / N for t in range(N + 1)]
    return ([(sign * math.sqrt(A + B * w - R), w) for w in ws]
            + [(sign * math.sqrt(A + B * w + R), w) for w in reversed(ws)])


ALT = ("Two panels. Left: a dashed square centred at the origin and a shaded band shaped like a parabola opening "
       "to the left, whose two arms cross the square near its top and bottom edges. Right: the square with two "
       "curved horizontal strips near its top and bottom and two curved vertical strips near its left and right "
       "sides, drawn as outlines; where they cross, four small curved boxes hold many dots.")


@figure("n10-hors-henon-square", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def henon_square(a, b):
    a.view(-5.2, 6.3, -3.6, 3.6)
    a.region(IMAGE, color="series1", k=0.75, edge="series1", width=style.VECTOR)
    a.path(SQ, color="ink", width=style.VECTOR, dash="dashed", closed=True)
    a.label((R, R), "Q", pos="above right", size="footnotesize")
    a.label((5.0, 2.2), "F(Q)", pos="center", size="footnotesize", color="series1")
    a.point((0, 0), "0", pos="below left", r=1.2, size="scriptsize")
    b.view(-3.5, 3.5, -3.5, 3.5)
    b.path(SQ, color="ink", width=style.VECTOR, closed=True)
    for s in (1, -1):
        b.region(hstrip(s), color="series1", k=0.7, edge="series1", width=style.CONSTR)
        b.path(vstrip(s), color="series2", width=style.VECTOR, closed=True)
    for p in PERIODIC:
        b.point(p, r=0.45)
    b.label((0, R), "F^{-1}(Q) \\cap Q", pos="above", size="scriptsize", color="series2")
    b.label((R, 0), "F(Q) \\cap Q", pos=0, size="scriptsize", color="series1")
    a.caption = "$Q$ and $F(Q)$"
    b.caption = "the strips and $F^8(z) = z$"
