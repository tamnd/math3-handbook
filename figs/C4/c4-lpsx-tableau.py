"""C4, Chapter 5, fig:lpsx-tableau. Three tableaux of the diet problem and the two pivots between them.

The diet problem in standard form has the columns x1, x2, s1, s2, s3 (two foods and three surplus variables) and the
rows 2x1 + x2 - s1 = 4, x1 + x2 - s2 = 3, x1 + 3x2 - s3 = 6, with the cost 3x1 + 2x2. The program starts the tableau
simplex method of _c4lp at the basis {x1, s1, s2}, the vertex (6, 0) with cost 18, and pivots by Dantzig's rule. It
checks each tableau entry by entry against the numbers drawn: x2 enters and s2 leaves (the ratios are 2, 8/5 and
3/2), then s3 enters and s1 leaves (the ratios are 3 and 1), and the last cost row has no negative entry. The cost
row holds the reduced costs and, in its last place, minus the cost."""

from fractions import Fraction as Fr

from _c4lp import Tableau
from mhb.figlib import WIDE, figure

A = [[2, 1, -1, 0, 0], [1, 1, 0, -1, 0], [1, 3, 0, 0, -1]]
NAMES = ["x_1", "x_2", "s_1", "s_2", "s_3"]
H = Fr(1, 2)
EXPECT = [
    ([0, 2, 3], [[1, 3, 0, 0, -1, 6], [0, 5, 1, 0, -2, 8], [0, 2, 0, 1, -1, 3]], [0, -7, 0, 0, 3, -18], (2, 1)),
    ([0, 2, 1], [[1, 0, 0, -3 * H, H, 3 * H], [0, 0, 1, -5 * H, H, H], [0, 1, 0, H, -H, 3 * H]],
     [0, 0, 0, 7 * H, -H, -15 * H], (1, 4)),
    ([0, 4, 1], [[1, 0, -1, 1, 0, 1], [0, 0, 2, -5, 1, 1], [0, 1, 1, -2, 0, 2]], [0, 0, 1, 1, 0, -7], None),
]
T = Tableau(A, [4, 3, 6], [3, 2, 0, 0, 0], [0, 2, 3])
STEPS = []
for basis, rows, cost, piv in EXPECT:
    assert T.basis == basis and T.T == [[Fr(v) for v in r] for r in rows] and T.R == [Fr(v) for v in cost]
    s = T.entering("dantzig")
    if piv is None:
        assert s is None
        STEPS.append((T.basis[:], [r[:] for r in T.T], T.R[:], None))
        break
    r = T.leaving(s)
    assert (r, s) == piv
    STEPS.append((T.basis[:], [r_[:] for r_ in T.T], T.R[:], (r, s)))
    T.pivot(r, s)
assert T.point()[:2] == [1, 2] and T.value() == 7


def tex(v):
    """A rational number as TeX writes it in a table: 3, -5/2."""
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"


COLS = [1.0, 2.0, 3.0, 4.0, 5.0, 6.3]
DY = 0.55
HERE = [r"vertex $(6, 0)$, cost 18", r"vertex $(\tfrac32, \tfrac32)$, cost $\tfrac{15}2$", r"vertex $(1, 2)$, cost 7"]
NOTES = [r"$x_2$ enters, $s_2$ leaves", r"$s_3$ enters, $s_1$ leaves", "no negative reduced cost"]

ALT = ("Three tableaux of the diet problem stacked from top to bottom. Each has a header row x1, x2, s1, s2, s3 and "
       "the right-hand side, three rows named by their basic variables, and a cost row under a rule. The first "
       "tableau is at the vertex (6, 0) with cost 18; its pivot entry 2 in the column of x2 is boxed. The second is "
       "at (3/2, 3/2) with cost 15/2; its pivot entry 1/2 in the column of s3 is boxed. The third is at (1, 2) with "
       "cost 7, and every reduced cost in it is 0 or positive.")


@figure("c4-lpsx-tableau", size=(WIDE, 3.6), alt=ALT)
def tableau(c):
    top = 0.0
    for k, (basis, rows, cost, piv) in enumerate(STEPS):
        y = top
        for j, x in enumerate(COLS[:5]):
            c.label((x, y), NAMES[j], pos="center", size="footnotesize", color="muted")
        c.label((COLS[5], y), r"\text{rhs}", pos="center", size="footnotesize", color="muted")
        for i, row in enumerate(rows):
            yy = y - DY * (i + 1)
            c.label((0, yy), NAMES[basis[i]], pos="center", size="footnotesize", color="muted")
            for j, v in enumerate(row):
                c.label((COLS[j], yy), tex(v), pos="center", size="footnotesize")
            if piv is not None and piv[0] == i:
                x = COLS[piv[1]]
                c.path([(x - 0.42, yy - 0.24), (x + 0.42, yy - 0.24), (x + 0.42, yy + 0.24), (x - 0.42, yy + 0.24)],
                       color="accent", width=0.9, closed=True)
        yc = y - DY * 4 - 0.1
        c.segment((-0.4, yc + 0.32), (6.8, yc + 0.32), color="ink", width=0.4)
        c.segment((5.65, y + 0.25), (5.65, yc - 0.25), color="ink", width=0.4)
        c.label((0, yc), r"\bar c", pos="center", size="footnotesize", color="muted")
        for j, v in enumerate(cost):
            c.label((COLS[j], yc), tex(v), pos="center", size="footnotesize")
        c.text((7.1, y - 1.5 * DY), HERE[k], pos="right", size="footnotesize")
        c.text((7.1, y - 2.5 * DY), NOTES[k], pos="right", size="footnotesize",
               color="accent" if piv is not None else "ink")
        top = yc - 0.75
