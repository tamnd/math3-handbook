"""G14, Chapter 4, fig:sfin-graded. The dimensions of M_m and of h^0 of the twists of its sheaf, for M = k[x, y]/(x^2, xy).

The program counts the monomials outside the ideal. The sheaf is the skyscraper at one point, so h^0 = 1 for each twist.
"""

from mhb.figlib import FULL, figure

LOW, HIGH = -4, 6


def dim(m):
    return sum(1 for a in range(m + 1) if not (a >= 2 or (a >= 1 and m - a >= 1)))


M = {m: dim(m) for m in range(LOW, HIGH + 1)}
assert [M[m] for m in range(-1, 5)] == [0, 1, 2, 1, 1, 1]
SHEAF = 1      # the length of k[x, y]/(x^2, xy) on the piece y != 0, and it is 0 on the piece x != 0

ALT = ("Points over m from -4 to 6. The dots for dim M_m are 0 for negative m, then 1, 2, 1, 1, 1, 1, 1. The rings for "
       "h^0 of the sheaf are 1 for each m. Dots and rings agree at m = 0 and from m = 2 on.")


@figure("g14-sfin-graded", size=(FULL, 1.75), alt=ALT)
def graded(c):
    for y in (1, 2):
        c.segment((LOW - 0.4, y), (HIGH + 0.4, y), color="light", width=0.5)
        c.label((LOW - 0.6, y), str(y), pos="left", size="footnotesize", color="muted")
    c.segment((LOW - 0.4, 0), (HIGH + 0.4, 0), color="muted", width=0.7)
    c.label((LOW - 0.6, 0), "0", pos="left", size="footnotesize", color="muted")
    for m in range(LOW, HIGH + 1):
        c.point((m, SHEAF), color="series2", hollow=True, r=4.2)
        c.point((m, M[m]), color="series1", r=2.4)
        c.label((m, -0.2), str(m), pos="below", size="footnotesize")
    c.label((HIGH + 0.45, -0.2), "m", pos="below right", size="small")
    c.label((1.2, 2.3), r"\dim M_1 = 2", pos="right", color="series1", size="small")
    c.label((-2.5, 1.2), r"h^0(\widetilde{M}(m)) = 1", pos="above", color="series2", size="small")
