"""C21, Chapter 2, fig:zsum-two-by-n. The lower envelope of a game with two rows.

The matrix has the rows (0, 3, 2, 5) and (4, 1, 3, 0). Against column j the strategy (t, 1 - t) gets the line
L_j(t) = t a_1j + (1 - t) a_2j, so L_1 = 4 - 4t, L_2 = 1 + 2t, L_3 = 3 - t and L_4 = 5t. The program checks these
lines, and checks on a fine grid that the lower envelope g = min_j L_j has its largest value 2 at t = 1/2, where
L_1 = L_2 = 2 and L_3 = L_4 = 5/2.
"""

from fractions import Fraction as F

from mhb.figlib import figure

A = [[0, 3, 2, 5], [4, 1, 3, 0]]
L = [lambda t, j=j: t * A[0][j] + (1 - t) * A[1][j] for j in range(4)]
for t in (F(0), F(1, 3), F(1)):
    assert [Lj(t) for Lj in L] == [4 - 4 * t, 1 + 2 * t, 3 - t, 5 * t]
g = lambda t: min(Lj(t) for Lj in L)
grid = [F(k, 1000) for k in range(1001)]
top = max(grid, key=g)
assert top == F(1, 2) and g(top) == 2
assert [Lj(top) for Lj in L] == [2, 2, F(5, 2), F(5, 2)]

# the corners of the envelope: 0, the crossings of L_4 with L_2 (t = 1/3), L_2 with L_1 (t = 1/2), and 1
corners = [F(0), F(1, 3), F(1, 2), F(1)]
assert all(g(c) == min(Lj(c) for Lj in L) for c in corners)
for a, b in zip(corners, corners[1:]):
    mid = (a + b) / 2
    assert g(mid) == (g(a) + g(b)) / 2  # g is linear between the corners

ALT = ("A graph over t from 0 to 1 with heights from 0 to 5. Four ink lines: L_1 falls from 4 to 0, L_2 rises from "
       "1 to 3, L_3 falls from 3 to 2, and L_4 rises from 0 to 5. Their lower envelope is drawn in accent: it "
       "follows L_4 up to t = 1/3, then L_2 up to t = 1/2, then L_1 down to 0. Its top point (1/2, 2) is marked, "
       "with dashed helper lines to the axes.")

ENDS = [(4, 0), (1, 3), (3, 2), (0, 5)]
NAMES = [("L_1", 0.88, 4 - 4 * 0.88, "above right"), ("L_2", 1.0, 3, "right"), ("L_3", 1.0, 2, "right"),
         ("L_4", 1.0, 5, "right")]


@figure("c21-zsum-two-by-n", size=(3.6, 2.5), aspect="auto", alt=ALT)
def two_by_n(p):
    p.axes(0, 1, 0, 5.2, xlabel="t", ylabel="", xticks=(0, 0.5, 1), yticks=(1, 2, 3, 4, 5),
           xticklabels=("0", r"\tfrac12", "1"), yticklabels=("1", "2", "3", "4", "5"), over=0.06)
    for a, b in ENDS:
        p.segment((0, a), (1, b), color="ink", width=0.8)
    p.polyline([(float(c), float(g(c))) for c in corners], color="accent", width=1.6)
    p.helper((0.5, 0), (0.5, 2))
    p.helper((0, 2), (0.5, 2))
    p.point((0.5, 2), r=1.9)
    for name, x, y, pos in NAMES:
        p.label((x, y), name, pos=pos, gap=3, size="footnotesize")
