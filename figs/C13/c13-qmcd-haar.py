"""C13, Chapter 5, fig:qmcd-haar. Left: five points and the 16 dyadic squares of side 1/4 (the shape r = 2 for m = 4,
since 2^3 <= 2 n = 10 < 2^4); the empty squares are shaded. Right: the Haar function h_R = s_I(x_1) s_J(x_2) of one
empty square R = [1/2, 3/4) x [1/2, 3/4), with s_I = +1 on the left half of I and -1 on the right half.
Checked: m = 4; the five points lie in five different squares, so 11 squares are empty; for each of the five shapes
2^(-r) x 2^(r-4), r = 0, ..., 4, exactly 11 rectangles are empty, as in Section 5.5; R is empty."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure  # noqa: E402

PTS = [(0.1, 0.7), (0.3, 0.2), (0.55, 0.9), (0.7, 0.45), (0.9, 0.05)]
N = len(PTS)
M = next(m for m in range(1, 20) if 2 ** (m - 1) <= 2 * N < 2 ** m)
assert M == 4


def cell(p, r):
    return int(p[0] * 2 ** r), int(p[1] * 2 ** (M - r))


for r in range(M + 1):
    assert 2 ** M - len({cell(p, r) for p in PTS}) == 11
FULLSQ = {cell(p, 2) for p in PTS}
EMPTY = [(i, j) for i in range(4) for j in range(4) if (i, j) not in FULLSQ]
assert len(EMPTY) == 11
R = (2, 2)
assert R in EMPTY

ALT = ("Left: a unit square cut into a 4 by 4 grid of small squares, with five dots in five different small squares; "
       "the 11 small squares without a dot are shaded. Right: one of the empty small squares, cut into four quarters "
       "marked plus 1 at the lower left and upper right and minus 1 at the lower right and upper left.")


@figure("c13-qmcd-haar", size=(4.4, 2.1), panels=2, share=False, alt=ALT)
def draw(a, b):
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink")
    for i, j in EMPTY:
        x, y = i / 4, j / 4
        a.region([(x, y), (x + 0.25, y), (x + 0.25, y + 0.25), (x, y + 0.25)], color="accent")
    for t in (0.25, 0.5, 0.75):
        a.segment((t, 0), (t, 1), color="muted", width=0.4)
        a.segment((0, t), (1, t), color="muted", width=0.4)
    for p in PTS:
        a.point(p, color="ink", r=1.8)
    x0, y0 = R[0] / 4, R[1] / 4
    a.region([(x0, y0), (x0 + 0.25, y0), (x0 + 0.25, y0 + 0.25), (x0, y0 + 0.25)], color="accent",
             edge="accent", width=1.2)
    a.label((x0 + 0.125, y0 + 0.125), "R", pos="center", size="footnotesize")
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", width=1.2)
    b.segment((0.5, 0), (0.5, 1), color="ink")
    b.segment((0, 0.5), (1, 0.5), color="ink")
    for (u, v), s in (((0.25, 0.25), "+1"), ((0.75, 0.25), "-1"), ((0.25, 0.75), "-1"), ((0.75, 0.75), "+1")):
        b.label((u, v), s, pos="center", size="footnotesize")
    b.label((0, 0), r"\tfrac{1}{2}", pos="below", size="footnotesize")
    b.label((1, 0), r"\tfrac{3}{4}", pos="below", size="footnotesize")
    b.label((0, 0), r"\tfrac{1}{2}", pos="left", size="footnotesize")
    b.label((0, 1), r"\tfrac{3}{4}", pos="left", size="footnotesize")
