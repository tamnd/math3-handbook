"""G14, Chapter 12, fig:chgr-commute. D: xy = 0 and D': x(y - x) = 0, and their pull-backs to the blow-up of the origin."""

from mhb.figlib import FULL, figure


def power(poly, k):
    """The largest power of the variable k that divides the polynomial {exponents: coefficient}."""
    return min(e[k] for e in poly)


D, D1 = {(1, 1): 1}, {(1, 1): 1, (2, 0): -1}
# chart y = xs with the variables (x, s): the new line P is x = 0
left = [{(i + j, j): a for (i, j), a in f.items()} for f in (D, D1)]
# chart x = yu with the variables (y, u): P is y = 0, and L is u = 0
right = [{(i + j, i): a for (i, j), a in f.items()} for f in (D, D1)]
assert [power(f, 0) for f in left] == [power(f, 0) for f in right] == [2, 2]
assert [power(f, 1) for f in right] == [1, 1]
assert left == [{(2, 1): 1}, {(2, 1): 1, (2, 0): -1}]          # x^2 s and x^2 (s - 1): C is s = 0, C' is s = 1

ALT = ("Left: three lines through one point. The vertical line L belongs to D and to D'. The horizontal line M belongs to D "
       "only, and the diagonal line M' to D' only. Right: a horizontal line P, marked 2, crossed by three separate lines L, "
       "C' and C. The lines L and P together are E.")


@figure("g14-chgr-commute", size=(FULL, 2.2), alt=ALT)
def commute(c):
    c.segment((0, -1.4), (0, 1.4), color="ink", width=1.8)
    c.segment((-1.6, 0), (1.6, 0), color="series1", width=1.4)
    c.segment((-1.3, -1.3), (1.3, 1.3), color="series2", width=1.4)
    c.point((0, 0), r=2.4)
    c.label((0, 1.4), "L", pos="above")
    c.label((1.6, 0), "M", pos="right", color="series1")
    c.label((1.3, 1.3), "M'", pos="right", color="series2")
    c.label((0, -1.4), r"D = L + M,\ \ D' = L + M'", pos="below", size="small", gap=8)
    c.arrow((4.0, 0), (2.7, 0), width=0.9)
    c.label((3.35, 0), r"\pi", pos="above", size="small")
    x0 = 7.0
    c.segment((x0 - 2.3, 0), (x0 + 2.3, 0), color="ink", width=1.8)
    c.label((x0 + 2.3, 0), "2P", pos="right")
    for dx, name, color, width in ((-1.4, "L", "ink", 1.8), (0.1, "C'", "series2", 1.4), (1.5, "C", "series1", 1.4)):
        c.segment((x0 + dx, -1.4), (x0 + dx, 1.4), color=color, width=width)
        c.label((x0 + dx, 1.4), name, pos="above", color=color)
    c.label((x0, -1.4), r"E = L + 2P,\ \ \pi^\ast D = E + C,\ \ \pi^\ast D' = E + C'", pos="below", size="small", gap=8)
