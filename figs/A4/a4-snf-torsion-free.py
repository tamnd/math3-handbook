"""A4, Chapter 9, fig:snf-torsion-free. Two complements of the torsion submodule of M = Z + Z/6.

M is drawn as the points (a, b) for a = 0..8 and b = 0..5, the row b for the class b mod 6. The torsion submodule
is {(0, b)}, the column a = 0. The program checks that Z(1, 0) and Z(1, 1) each meet the column only in (0, 0), and
that every (a, b) is uniquely (0, b') + k (1, 0) and uniquely (0, b'') + k (1, 1), with k = a in both, so that
both are complements (cor:snf-torsion-split).
"""

from mhb.figlib import FULL, figure

A, B = 8, 6
PTS = [(a, b) for a in range(A + 1) for b in range(B)]


def mult(k, v):
    return (k * v[0], (k * v[1]) % B)


for v in ((1, 0), (1, 1)):
    line = {mult(k, v) for k in range(-20, 21)}
    assert {p for p in line if p[0] == 0} == {(0, 0)}
    for a, b in PTS:
        sols = [(bb, k) for bb in range(B) for k in range(-20, 21) if (k * v[0], (bb + k * v[1]) % B) == (a, b)]
        assert sols == [((b - a * v[1]) % B, a)]

ALT = ("Two panels, each a grid of points with a from 0 to 8 across and b from 0 to 5 up. The column a = 0 is shaded "
       "in both. Left: the bottom row b = 0 is marked and joined by a line. Right: the points (a, a mod 6) are marked, "
       "climbing one row at each step from (0, 0) to (5, 5), then starting again at (6, 0) and climbing to (8, 2).")


def grid(c):
    c.view(-0.6, A + 0.6, -0.9, B - 0.4)
    c.region([(-0.35, -0.35), (0.35, -0.35), (0.35, B - 0.65), (-0.35, B - 0.65)], color="muted")
    for p in PTS:
        c.point(p, color="muted", r=1.0)
    for b in range(B):
        c.label((-0.35, b), str(b), pos="left", size="scriptsize")
    for a in (0, 4, 8):
        c.label((a, -0.35), str(a), pos="below", size="scriptsize")


@figure("a4-snf-torsion-free", size=(FULL * 0.85, 1.7), panels=2, alt=ALT)
def torsion_free(left, right):
    grid(left)
    grid(right)
    left.segment((0, 0), (A, 0), color="accent", width=0.8)
    for k in range(A + 1):
        left.point(mult(k, (1, 0)), color="accent", r=2.0)
    for k in range(A + 1):
        p, q = mult(k, (1, 1)), mult(k + 1, (1, 1))
        right.point(p, color="accent", r=2.0)
        if k < A and q[1] > p[1]:
            right.segment(p, q, color="accent", width=0.8)
