"""T2, Chapter 7, fig:unth-norm-equation. The solutions of x^2 - 2y^2 = 7 with |x| <= 14, in two classes.

The program checks the list of solutions by trying all pairs, and that multiplication by 3 + 2 sqrt 2 keeps the classes.
"""

import math

from mhb.figlib import WIDE, figure

M, N = 14, 10
SOL = {(x, y) for x in range(-M, M + 1) for y in range(-N, N + 1) if x * x - 2 * y * y == 7}


def orbit(p):
    out = {p}
    for s in (1, -1):
        x, y = p
        for _ in range(4):
            x, y = 3 * x + s * 4 * y, s * 2 * x + 3 * y
            out.add((x, y))
    return out | {(-x, -y) for x, y in out}


C1, C2 = orbit((3, 1)), orbit((3, -1))
assert len(SOL) == 12 and not C1 & C2 and SOL <= C1 | C2
assert C2 == {(x, -y) for x, y in C1} and (13, 9) in C1 and (5, 3) in C2
ALT = ("The two branches of the hyperbola x^2 - 2y^2 = 7. Twelve integer points lie on it. Filled dots, among them (3, 1), "
       "(13, 9) and (5, -3), and circles, among them (3, -1), (5, 3) and (13, -9), alternate along each branch.")


@figure("t2-unth-norm-equation", size=(WIDE * 0.94, 3.5), alt=ALT)
def plot(c):
    c.axes(-M - 0.8, M + 0.8, -N - 0.2, N + 0.2, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.5, zero="")
    for s in (1, -1):
        ys = [N * k / 60 for k in range(-60, 61)]
        c.path([(s * math.sqrt(7 + 2 * y * y), y) for y in ys], color="muted", width=0.8)
    for p in sorted(SOL):
        c.point(p, color="accent", hollow=p in C2, r=2.3)
    for p, pos in (((3, 1), "right"), ((3, -1), "right"), ((5, 3), "right"), ((5, -3), "right"), ((13, 9), "left"),
                   ((13, -9), "left")):
        c.label(p, f"({p[0]}, {p[1]})", pos=pos, size="footnotesize", gap=7)
