"""A20, Chapter 4, fig:rirt-fibonacci. The roots of (2, -3; -3, 2) in the plane of x alpha_1 + y alpha_2, with
q(x, y) = x^2 - 3xy + y^2 = (gamma | gamma)/2. Checked: the positive real roots of height at most 11, found as the orbit
of the simple roots under the Weyl group, are (1, 0), (0, 1), (1, 3), (3, 1), (3, 8), (8, 3), and all have q = 1; the
positive imaginary roots of height at most 12, found as the images of the set K (Section 4.6), are exactly the points
of Q_+ with q < 0 and height at most 12; the lines q = 0 have the slopes (3 - sqrt 5)/2 and (3 + sqrt 5)/2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from math import sqrt  # noqa: E402

A = ((2, -3), (-3, 2))
H = 12


def pair(i, v):
    return sum(A[i][j] * v[j] for j in range(2))


def refl(i, v):
    w = list(v)
    w[i] -= pair(i, v)
    return tuple(w)


def q(v):
    return v[0] * v[0] - 3 * v[0] * v[1] + v[1] * v[1]


def orbit(start, bound):
    seen, todo = set(), list(start)
    while todo:
        v = todo.pop()
        if v in seen or abs(v[0]) + abs(v[1]) > bound:
            continue
        seen.add(v)
        todo += [refl(0, v), refl(1, v)]
    return seen


REAL = sorted(v for v in orbit([(1, 0), (0, 1)], 200) if min(v) >= 0 and sum(v) <= 11)
assert set(REAL) == {(1, 0), (0, 1), (1, 3), (3, 1), (3, 8), (8, 3)}
assert all(q(v) == 1 for v in REAL)
PTS = [(x, y) for x in range(H + 1) for y in range(H + 1) if 0 < x + y <= H]
K = [v for v in PTS if min(v) >= 1 and pair(0, v) <= 0 and pair(1, v) <= 0]
IMAG = sorted(v for v in orbit(K, 200) if min(v) >= 0 and sum(v) <= H)
assert IMAG == sorted(v for v in PTS if q(v) < 0)
S1, S2 = (3 - sqrt(5)) / 2, (3 + sqrt(5)) / 2
assert abs(S1 * S1 - 3 * S1 + 1) < 1e-12 and abs(S2 * S2 - 3 * S2 + 1) < 1e-12


def branch(lo, hi, n=120):
    """The branch of q = 1 near the line y = S1 x, as points (x, y) with x from lo to hi."""
    pts = []
    for k in range(n + 1):
        x = lo + (hi - lo) * k / n
        y = (3 * x - sqrt(5 * x * x + 4)) / 2         # the smaller root of y^2 - 3xy + x^2 - 1 = 0
        pts.append((x, y))
    return pts


ALT = ("A quarter plane with axes x and y up to 9. Two dashed lines from the origin with slopes about 0.38 and 2.62. "
       "Two curves, the branches of the hyperbola q = 1, run outside the dashed lines and approach them. "
       "Six large dots "
       "lie on the curves: (1, 0), (3, 1), (8, 3) on the lower branch and (0, 1), (1, 3), (3, 8) on the upper branch. "
       "Small dots fill the region between the dashed lines up to x + y = 12, starting at (1, 1).")


@figure("a20-rirt-fibonacci", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = 9.6
    c.view(-1.0, m + 0.6, -1.0, m + 0.6)
    c.segment((-0.3, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -0.3), (0, m), color="muted", width=0.5)
    c.label((m, 0), "x", pos="right", size="footnotesize")
    c.label((0, m), "y", pos="above", size="footnotesize")
    for k in range(2, 10, 2):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3.5)
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3.5)
    c.segment((0, 0), (m, m * S1), color="muted", width=0.6, dash="dashed")
    c.segment((0, 0), (m / S2, m), color="muted", width=0.6, dash="dashed")
    low = branch(1.0, m)
    c.curve(low)
    c.curve([(y, x) for x, y in low])
    for v in IMAG:
        c.point(v, r=1.0, color="muted")
    for v in REAL:
        c.point(v, r=2.4)
    for v, pos in (((3, 1), "below right"), ((8, 3), "below right"), ((1, 3), "above left"), ((3, 8), "above left")):
        c.label(v, "(%d, %d)" % v, pos=pos, size="scriptsize", gap=3.0)
