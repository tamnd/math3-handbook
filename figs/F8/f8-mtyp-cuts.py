"""F8 Chapter 7, fig:mtyp-cuts. The kinds of non-realized types over Q in a dense order, as cuts (L, U).

Each row draws the same rational points -2, -1, 0, 1, 7/5, 3/2, 2 and a mark where the cut lies. The rows are the cut
at -infinity (L empty), the cut 0^+ (L = the points <= 0), the cut 0^- (L = the points < 0) and the cut at sqrt(2).
The program checks with exact fractions that in each row L and U split the points, that each point of L is below
each point of U, that the mark lies between L and U, that 0 is the largest point of L in the row 0^+ and the
smallest point of U in the row 0^-, and that (7/5)^2 < 2 < (3/2)^2 in the last row.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

PTS = [Q(-2), Q(-1), Q(0), Q(1), Q(7, 5), Q(3, 2), Q(2)]
ROOT = 1.4142135623730951
ROWS = [  # name, test for L, position of the mark
    (r"-\infty", lambda q: False, -2.6),
    (r"0^+", lambda q: q <= 0, 0.17),
    (r"0^-", lambda q: q < 0, -0.17),
    (r"\sqrt{2}", lambda q: q * q < 2 or q < 0, ROOT),
]

for name, inL, mark in ROWS:
    L = [q for q in PTS if inL(q)]
    U = [q for q in PTS if not inL(q)]
    assert sorted(L + U) == PTS and all(a < b for a in L for b in U)
    assert all(float(a) < mark for a in L) and all(mark < float(b) for b in U)
    if name == r"0^+":
        assert max(L) == 0
    if name == r"0^-":
        assert min(U) == 0
    if name == r"\sqrt{2}":
        assert max(L) == Q(7, 5) and min(U) == Q(3, 2) and Q(7, 5) ** 2 < 2 < Q(3, 2) ** 2
assert ROWS[0][1](Q(-2)) is False

ALT = ("Four horizontal lines, one below the other, labeled minus infinity, 0 plus, 0 minus and the square root of "
       "2. Each carries the same seven rational points from -2 to 2. Points of the lower set are full dots and "
       "points of the upper set are empty dots. A colored bar marks the cut: left of all points, just right of 0, "
       "just left of 0, and between 7/5 and 3/2.")

S = 1.7


@figure("f8-mtyp-cuts", size=(FULL * 0.9, 2.4), alt=ALT)
def cuts(c):
    dy = 0.62
    for k, (name, inL, mark) in enumerate(ROWS):
        y = -dy * k
        c.segment((-2.9 * S, y), (2.5 * S, y), color="muted", width=0.6)
        c.segment((mark * S, y - 0.2), (mark * S, y + 0.2), color="accent", width=1.6)
        for q in PTS:
            c.point((float(q) * S, y), r=2.0, hollow=not inL(q))
        c.label((-3.05 * S, y), name, pos="left", size="footnotesize", gap=2)
    y = -dy * (len(ROWS) - 1)
    for q, txt in ((-2, "-2"), (-1, "-1"), (0, "0"), (1, "1"), (2, "2")):
        c.label((q * S, y), txt, pos="below", size="footnotesize", gap=5)
    c.label((1.45 * S, y), r"\tfrac{7}{5}\ \tfrac{3}{2}", pos="below", size="scriptsize", gap=5)
