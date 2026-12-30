"""A20, Chapter 4, fig:rirt-imaginary. The set K of the points gamma = x alpha_1 + y alpha_2 of Q_+ with connected
support and <gamma, alpha_i^vee> <= 0 for the matrix (2, -3; -3, 2), and its images under r_1, r_2, r_1 r_2 and r_2 r_1,
of height at most 16. Checked: K is the set of (x, y) with x, y >= 1, 2x <= 3y and 2y <= 3x; every image lies in Q_+;
an image that lies in K is a fixed point on the boundary of K; and every drawn point has q = x^2 - 3xy + y^2 < 0, so it
lies strictly between the two lines q = 0."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

from math import sqrt  # noqa: E402

A = ((2, -3), (-3, 2))
H = 16


def pair(i, v):
    return sum(A[i][j] * v[j] for j in range(2))


def refl(i, v):
    w = list(v)
    w[i] -= pair(i, v)
    return tuple(w)


def q(v):
    return v[0] * v[0] - 3 * v[0] * v[1] + v[1] * v[1]


PTS = [(x, y) for x in range(H + 1) for y in range(H + 1) if 0 < x + y <= H]
K = [v for v in PTS if min(v) >= 1 and pair(0, v) <= 0 and pair(1, v) <= 0]
assert set(K) == {(x, y) for x, y in PTS if x >= 1 and y >= 1 and 2 * x <= 3 * y and 2 * y <= 3 * x}
WORDS = [(0,), (1,), (1, 0), (0, 1)]           # r_1, r_2, r_1 r_2, r_2 r_1 (the right letter acts first)
IMG = set()
for v in K:
    for w in WORDS:
        u = v
        for i in reversed(w):
            u = refl(i, u)
        assert min(u) >= 0
        if sum(u) <= H and u not in K:
            IMG.add(u)
        if u in K:
            assert u == v and (2 * v[0] == 3 * v[1] or 2 * v[1] == 3 * v[0])
IMG = sorted(IMG)
assert all(q(v) < 0 for v in K + IMG)
assert (4, 2) in IMG and (7, 3) in IMG and (2, 4) in IMG
S1, S2 = (3 - sqrt(5)) / 2, (3 + sqrt(5)) / 2

ALT = ("A quarter plane with axes x and y up to 14. Two dashed lines from the origin with slopes about 0.38 and 2.62. "
       "Two thin rays from the origin through (3, 2) and (2, 3). Filled dots fill the narrow sector "
       "between the thin rays: "
       "the points of K, starting at (1, 1). Hollow dots lie outside that sector but inside the dashed lines, for "
       "example (4, 2), (7, 3), (2, 4) and (3, 7).")


@figure("a20-rirt-imaginary", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    m = 14.5
    c.view(-1.2, m + 0.6, -1.2, m + 0.6)
    c.segment((-0.3, 0), (m, 0), color="muted", width=0.5)
    c.segment((0, -0.3), (0, m), color="muted", width=0.5)
    c.label((m, 0), "x", pos="right", size="footnotesize")
    c.label((0, m), "y", pos="above", size="footnotesize")
    for k in range(2, 15, 2):
        c.label((k, 0), str(k), pos="below", size="scriptsize", gap=3.5)
        c.label((0, k), str(k), pos="left", size="scriptsize", gap=3.5)
    for s in (S1, S2):
        e = (m, m * s) if s < 1 else (m / s, m)
        c.segment((0, 0), e, color="accent", width=0.6, dash="dashed")
    c.segment((0, 0), (m, m * 2 / 3), color="muted", width=0.4)
    c.segment((0, 0), (m * 2 / 3, m), color="muted", width=0.4)
    for v in K:
        c.point(v, r=1.8)
    for v in IMG:
        c.point(v, r=1.8, hollow=True)
