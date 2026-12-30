"""A20, Chapter 4, fig:rirt-opening. The roots of the affine matrix (2, -2; -2, 2) at the points (x, y) for
x alpha_0 + y alpha_1, with height x + y between -9 and 9. The program finds the roots as the orbit of the simple roots
under the Weyl group (the real roots) together with the nonzero multiples of delta = (1, 1) (the imaginary roots), and
checks: the real roots are exactly the points with y - x = 1 or y - x = -1 in the window; r_0 r_1 moves
alpha_1 + n delta to alpha_1 + (n - 2) delta; and r_0, r_1 fix delta."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -2), (-2, 2))          # a_ij = <alpha_j, alpha_i^vee>
H = 9


def refl(i, v):
    """r_i(v) = v - <v, alpha_i^vee> alpha_i."""
    p = sum(A[i][j] * v[j] for j in range(2))
    w = list(v)
    w[i] -= p
    return tuple(w)


def real_roots(bound):
    seen, todo = set(), [(1, 0), (0, 1)]
    while todo:
        v = todo.pop()
        if v in seen or abs(v[0]) + abs(v[1]) > 4 * bound:
            continue
        seen.add(v)
        todo += [refl(0, v), refl(1, v)]
    return {v for v in seen if abs(v[0] + v[1]) <= bound}


REAL = sorted(real_roots(H))
IMAG = [(n, n) for n in range(-(H // 2), H // 2 + 1) if n != 0]
assert set(REAL) == {(x, y) for x in range(-H, H + 1) for y in range(-H, H + 1)
                     if abs(x + y) <= H and abs(y - x) == 1}
assert refl(0, (1, 1)) == (1, 1) and refl(1, (1, 1)) == (1, 1)
for n in range(-3, 5):
    assert refl(0, refl(1, (n, n + 1))) == (n - 2, n - 1)
ARROWS = [((n, n + 1), (n - 2, n - 1)) for n in (4, 2, 0, -2)]

ALT = ("Points in the plane with coordinates x and y. Filled dots lie on the two lines y = x + 1 and y = x - 1, "
       "from about (-5, -4) to (4, 5): these are the real roots. Hollow dots lie on the diagonal y = x at (n, n) for "
       "n from -4 to 4 without 0: these are the imaginary roots. Curved arrows on the upper line go from "
       "(4, 5) to (2, 3), from (2, 3) to (0, 1), from (0, 1) to (-2, -1) and from (-2, -1) to (-4, -3).")


def bend(p, q, h=0.55, n=30):
    """Points of a circular-looking arc from p to q, bulging by h to the upper left."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / ln, dx / ln
    if nx > 0:
        nx, ny = -nx, -ny
    pts = []
    for k in range(n + 1):
        t = 0.12 + 0.76 * k / n
        b = 4 * h * t * (1 - t)
        pts.append((p[0] + t * dx + b * nx, p[1] + t * dy + b * ny))
    return pts


@figure("a20-rirt-opening", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-6.2, 5.6, -5.4, 6.2)
    c.segment((-6, 0), (5.4, 0), color="muted", width=0.5)
    c.segment((0, -5.2), (0, 6.0), color="muted", width=0.5)
    c.label((5.4, 0), "x", pos="right", size="footnotesize")
    c.label((0, 6.0), "y", pos="above", size="footnotesize")
    for k in (-4, 4):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3.5)
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3.5)
    for p, q in ARROWS:
        c.path(bend(p, q), color="accent", width=0.8, arrow="->")
    for b in REAL:
        c.point(b, r=2.2)
    for b in IMAG:
        c.point(b, r=2.4, hollow=True)
    c.label((0, 1), r"\alpha_1", pos="right", size="footnotesize", gap=4.0)
    c.label((1, 0), r"\alpha_0", pos="below right", size="footnotesize", gap=3.0)
    c.label((1, 1), r"\delta", pos="right", size="footnotesize", gap=4.0)
