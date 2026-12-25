"""G13, Chapter 8, fig:qcoh-twist. The monomials x_0^(d - a) x_1^a that are sections of O(d) on the projective line."""

from mhb.figlib import FULL, figure

DS, AS = range(-2, 4), range(-3, 6)
KIND = {(a, d): (a >= 0) + (d - a >= 0) for d in DS for a in AS}
COUNT = {d: sum(KIND[a, d] == 2 for a in AS) for d in DS}
assert [COUNT[d] for d in DS] == [0, 0, 1, 2, 3, 4]          # d + 1 for d >= -1, and 0 below

ALT = ("A table of marks with a row for each d from -2 to 3 and a column for each a from -3 to 5. A vertical line "
       "stands left of the column a = 0, and a slanted line has the marks with a at most d on its left. The marks "
       "between the two lines are filled: none for d = -2 and -1, then 1, 2, 3 and 4. In the row d = -2 the mark at "
       "a = -1 is fainter than the others, because it lies on the wrong side of both lines. A column at the right "
       "has these numbers of filled marks.")


@figure("g13-qcoh-twist", size=(FULL, 2.5), alt=ALT)
def twist(c):
    sx, sy = 0.95, 0.62
    for (a, d), k in KIND.items():
        p = (a * sx, d * sy)
        if k == 2:
            c.point(p, color="accent", r=3.4)
        else:
            c.point(p, color="muted" if k == 1 else "light", r=1.9, hollow=True)
    c.segment((-0.5 * sx, -2.55 * sy), (-0.5 * sx, 3.6 * sy), color="ink", width=1.0)
    c.segment((-2.05 * sx, -2.55 * sy), (4.1 * sx, 3.6 * sy), color="ink", width=1.0)
    for d in DS:
        c.label((-4.3 * sx, d * sy), rf"d = {d}", pos="center", size="footnotesize")
        c.label((6.2 * sx, d * sy), str(COUNT[d]), pos="center", size="footnotesize")
    for a in AS:
        c.label((a * sx, -3.2 * sy), str(a), pos="center", size="footnotesize", color="muted")
    c.label((-4.3 * sx, -3.2 * sy), "a", pos="center", size="footnotesize", color="muted")
    c.label((-0.5 * sx, 4.05 * sy), r"a \ge 0", pos="center", size="footnotesize")
    c.label((4.4 * sx, 4.05 * sy), r"a \le d", pos="center", size="footnotesize")
    c.label((6.2 * sx, 4.05 * sy), r"\dim", pos="center", size="footnotesize")
