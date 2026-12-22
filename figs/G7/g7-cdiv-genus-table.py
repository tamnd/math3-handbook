"""G7, Chapter 8, fig:cdiv-genus-table. The monomials x^i y^j with i + j <= d - 3 for d = 1, ..., 7.

The program compares their number with (d - 1)(d - 2)/2 and lists the numbers below 11 that do not occur.
"""

from mhb.figlib import WIDE, figure, style

DOTS = {d: [(i, j) for i in range(d) for j in range(d) if i + j <= d - 3] for d in range(1, 8)}
G = [len(DOTS[d]) for d in range(1, 8)]
assert G == [(d - 1) * (d - 2) // 2 for d in range(1, 8)] == [0, 0, 1, 3, 6, 10, 15]
assert [n for n in range(10) if n not in G] == [2, 4, 5, 7, 8, 9]

ALT = ("Seven columns for the degrees 1 to 7. Each has a triangle of dots, empty for the degrees 1 and 2, and the number of "
       "its dots below: 0, 0, 1, 3, 6, 10 and 15.")


@figure("g7-cdiv-genus-table", size=(WIDE * 0.95, 1.6), alt=ALT, aspect="auto")
def table(c):
    s = 0.17
    c.view(-0.25, 7.15, -0.75, 1.35)
    for d, dots in DOTS.items():
        x = d - 1 + 0.35
        for i, j in dots:
            c.point((x + s * (i - (d - 3) / 2), 0.0 + s * 1.15 * j), color="accent", r=1.6)
        c.label((x, 1.2), str(d), pos="center", size="footnotesize")
        c.label((x, -0.55), str(G[d - 1]), pos="center", size="footnotesize")
    c.label((-0.12, 1.2), "d", pos="center", size="footnotesize")
    c.label((-0.12, -0.55), "g", pos="center", size="footnotesize")
    c.segment((-0.2, 1.02), (7.0, 1.02), color="muted", width=style.CONSTR)
    c.segment((-0.2, -0.32), (7.0, -0.32), color="muted", width=style.CONSTR)
