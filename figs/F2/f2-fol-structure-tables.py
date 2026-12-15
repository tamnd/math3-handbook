"""F2, Chapter 5, fig:fol-structure-tables. The structure A for the language {c, f, R} on the universe {0, 1, 2, 3},
as three tables and as a picture.

The program keeps the data of Example ex:fol-structures, draws the tables from it, and checks the facts of the text
that the figure shows: f(c) = f^4(c), each element has an R-successor different from itself, and no element is
R-related to c.
"""

import math

from mhb.figlib import FULL, figure

U = [0, 1, 2, 3]
C = 0
F = {0: 1, 1: 2, 2: 3, 3: 1}
R = {(0, 1), (0, 3), (1, 2), (2, 2), (2, 3), (3, 1)}


def f_iter(a, k):
    for _ in range(k):
        a = F[a]
    return a


assert f_iter(C, 1) == f_iter(C, 4)
assert all(any((a, b) in R and b != a for b in U) for a in U)
assert not any((a, C) in R for a in U)

ALT = ("Left, three tables for a structure on the universe 0, 1, 2, 3. The constant c is 0. The function f sends 0 to "
       "1, 1 to 2, 2 to 3 and 3 to 1. The relation R is a four by four table of zeros and ones, with ones at (0, 1), "
       "(0, 3), (1, 2), (2, 2), (2, 3) and (3, 1). Right, the same structure as a picture: four nodes, solid arrows "
       "for the pairs in R, including a loop at 2, dashed curved arrows for f, and the node 0 marked c.")

H_IN = 2.2
POS = {0: (6.4, 4.3), 1: (9.4, 4.3), 2: (9.4, 1.3), 3: (6.4, 1.3)}
RAD = 0.28


def trimmed(p, q, a=RAD + 0.05, b=RAD + 0.08):
    (x0, y0), (x1, y1) = p, q
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return (x0 + a * ux, y0 + a * uy), (x1 - b * ux, y1 - b * uy)


def bent(p, q, h, n=30):
    """Points on a quadratic curve from p to q that bends h cm to the left of the direction p to q."""
    (x0, y0), (x1, y1) = p, q
    d = math.hypot(x1 - x0, y1 - y0)
    mx, my = (x0 + x1) / 2 - h * (y1 - y0) / d, (y0 + y1) / 2 + h * (x1 - x0) / d
    pts = []
    for k in range(n + 1):
        t = k / n
        pts.append(((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1,
                    (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1))
    return pts


@figure("f2-fol-structure-tables", size=(FULL, H_IN), alt=ALT)
def tables(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    # the constant and the function
    c.label((0.3, 4.6), r"c^{\mathfrak{A}} = 0", pos="right", size="small", gap=0)
    dx = 0.55
    x0, y0 = 1.3, 3.55
    c.label((x0 - 0.1, y0), "a", pos="left", size="small", gap=0)
    c.label((x0 - 0.1, y0 - 0.55), r"f^{\mathfrak{A}}(a)", pos="left", size="small", gap=0)
    for k, a in enumerate(U):
        c.label((x0 + 0.3 + k * dx, y0), str(a), pos="center", size="small", color="muted")
        c.label((x0 + 0.3 + k * dx, y0 - 0.55), str(F[a]), pos="center", size="small")
    c.segment((x0, y0 - 0.27), (x0 + 0.05 + 4 * dx + 0.1, y0 - 0.27), color="muted", width=0.4)
    # the relation
    x0, y0 = 1.3, 2.05
    c.label((x0 - 0.1, y0 + 0.45), r"R^{\mathfrak{A}}", pos="left", size="small", gap=0)
    for k, b in enumerate(U):
        c.label((x0 + 0.3 + k * dx, y0 + 0.45), str(b), pos="center", size="small", color="muted")
    for r, a in enumerate(U):
        y = y0 - r * 0.45
        c.label((x0 + 0.05, y), str(a), pos="left", size="small", color="muted", gap=0)
        for k, b in enumerate(U):
            one = (a, b) in R
            c.label((x0 + 0.3 + k * dx, y), "1" if one else "0", pos="center", size="small",
                    color="ink" if one else "muted")
    c.segment((x0, y0 + 0.22), (x0 + 0.15 + 4 * dx, y0 + 0.22), color="muted", width=0.4)
    c.segment((x0, y0 + 0.22), (x0, y0 - 3 * 0.45 - 0.22), color="muted", width=0.4)
    # the picture
    for a, p in POS.items():
        c.circle(p, RAD, color="ink", width=0.5, fill="white")
        c.label(p, str(a), pos="center", size="small")
    c.circle(POS[C], RAD + 0.09, color="accent", width=0.5)
    c.label((POS[C][0] - 0.4, POS[C][1] + 0.3), "c", pos="left", size="small", color="accent", gap=0)
    for a, b in sorted(R):
        if a == b:
            x, y = POS[a]
            # a loop on the outer side of the node: the arc of a small circle between its two meeting points
            # with a circle slightly larger than the node
            c.arc((x + 0.3, y - 0.3), 0.22, 181, 89, color="ink", width=0.6, arrow="->")
            continue
        p, q = trimmed(POS[a], POS[b])
        c.path([p, q], color="ink", width=0.6, arrow="->")
    for a in U:
        p, q = trimmed(POS[a], POS[F[a]], RAD + 0.08, RAD + 0.12)
        c.path(bent(p, q, -0.45 if a != 3 else 0.45), color="muted", width=0.6, dash="dashed", arrow="->")
    lx, ly = 11.0, 3.4
    c.path([(lx, ly), (lx + 0.8, ly)], color="ink", width=0.6, arrow="->")
    c.label((lx + 1.0, ly), r"R^{\mathfrak{A}}", pos="right", size="footnotesize", gap=0)
    c.path([(lx, ly - 0.7), (lx + 0.8, ly - 0.7)], color="muted", width=0.6, dash="dashed", arrow="->")
    c.label((lx + 1.0, ly - 0.7), r"f^{\mathfrak{A}}", pos="right", size="footnotesize", gap=0)
