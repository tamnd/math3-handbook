"""A20, Chapter 4, fig:rirt-string. The alpha_0-string through alpha_1 for the affine matrix (2, -4; -1, 2), drawn at
the points (k, 1) for alpha_1 + k alpha_0 in the plane of x alpha_0 + y alpha_1. Checked: the eigenvalue of alpha_0^vee
on alpha_1 + k alpha_0 is -4 + 2k, so the values are -4, -2, 0, 2, 4; r_0 maps alpha_1 + k alpha_0 to
alpha_1 + (4 - k) alpha_0; and the middle point (2, 1) is delta, fixed by r_0 and r_1."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -4), (-1, 2))          # a_ij = <alpha_j, alpha_i^vee>


def pair(i, v):
    """<v, alpha_i^vee>."""
    return sum(A[i][j] * v[j] for j in range(2))


def refl(i, v):
    w = list(v)
    w[i] -= pair(i, v)
    return tuple(w)


STRING = [(k, 1) for k in range(5)]
EIG = [pair(0, v) for v in STRING]
assert EIG == [-4, -2, 0, 2, 4]
assert all(refl(0, (k, 1)) == (4 - k, 1) for k in range(5))
assert refl(0, (2, 1)) == (2, 1) and refl(1, (2, 1)) == (2, 1)
assert pair(0, (5, 1)) == 6 and pair(0, (-1, 1)) == -6       # the ends: one more step leaves the string

ALT = ("Five dots in a row at the points (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), labelled alpha_1, then delta at "
       "the middle point (2, 1), and alpha_1 + 4 alpha_0 at the right end. Under the dots "
       "are the numbers -4, -2, 0, 2, 4, the eigenvalues of the coroot of alpha_0. Two curved arrows "
       "marked r_0 join the two end dots and the two inner "
       "dots, and show that r_0 reverses the row and fixes the middle point.")


def arch(p, q, h, n=40):
    pts = []
    for k in range(n + 1):
        t = 0.06 + 0.88 * k / n
        pts.append((p[0] + t * (q[0] - p[0]), p[1] + 4 * h * t * (1 - t)))
    return pts


@figure("a20-rirt-string", size=(FULL, 1.8), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-1.0, 5.0, 0.35, 2.35)
    c.segment((0, 1), (4, 1), color="muted", width=0.5)
    for p, q, h in (((0, 1), (4, 1), 1.0), ((1, 1), (3, 1), 0.55)):
        c.path(arch(p, q, h), color="accent", width=0.8, arrow="<->")
    c.label((2, 2.0), "r_0", pos="above", size="footnotesize", gap=2.0)
    for v, e in zip(STRING, EIG):
        c.point(v, r=2.4)
        c.label((v[0], 0.62), str(e), pos="center", size="scriptsize")
    c.label((0, 1), r"\alpha_1", pos="left", size="footnotesize", gap=4.0)
    c.label((2, 1), r"\delta", pos="above", size="footnotesize", gap=3.5)
    c.label((4, 1), r"\alpha_1 + 4\alpha_0", pos="right", size="footnotesize", gap=4.0)
    c.label((-0.4, 0.62), r"\langle \cdot, \alpha_0^\vee \rangle", pos="left", size="scriptsize", gap=2.0)
