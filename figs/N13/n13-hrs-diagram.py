"""N13, Chapter 11, fig:hrs-diagram. The points (1/p, 1/q) for the restriction to the unit sphere, n = 2 and n = 3.

The two conditions are 1/p > (n+1)/(2n) and 1/q >= (n+1)/(n-1) (1 - 1/p). The point of the Stein-Tomas theorem is
1/p = (n+3)/(2(n+1)), 1/q = 1/2.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def knapp(n, s):
    return F(n + 1, n - 1) * (1 - s)


def dot(n):
    return F(n + 3, 2 * (n + 1)), F(1, 2)


def edge(n):
    return F(n + 1, 2 * n)


assert dot(2) == (F(5, 6), F(1, 2)) and dot(3) == (F(3, 4), F(1, 2))
for n in (2, 3):
    assert knapp(n, dot(n)[0]) == F(1, 2) and knapp(n, F(1)) == 0
    assert knapp(n, edge(n)) == edge(n)  # the lines meet on the diagonal
assert edge(2) == F(3, 4) and edge(3) == F(2, 3)

ALT = ("Two squares with 1/p to the right and 1/q upward. In each a line falls to the point (1, 0), a dashed "
       "vertical line cuts it, and the allowed region lies above the line and to the right of the dashed line. A dot "
       "marks the point of the line at the height 1/2. For n = 2 the region is all dark. For n = 3 the part to the "
       "right of the dot is dark, and a strip on its left is light.")


@figure("n13-hrs-diagram", size=(FULL * 0.95, 2.35), panels=2, share=True, alt=ALT)
def diagram(a, b):
    names = {F(3, 4): r"\frac34", F(5, 6): r"\frac56", F(2, 3): r"\frac23"}
    for c, n in ((a, 2), (b, 3)):
        e, d = edge(n), dot(n)
        done = e if n == 2 else d[0]
        c.view(-0.17, 1.17, -0.2, 1.17)
        if n == 3:
            c.region([(float(e), float(knapp(n, e))), (float(d[0]), 0.5), (float(d[0]), 1), (float(e), 1)], color="accent", k=0.85)
        c.region([(float(done), float(knapp(n, done))), (1, 0), (1, 1), (float(done), 1)], color="accent", k=0.5)
        c.axes(0, 1, 0, 1, xlabel="", ylabel="", xticks=[float(s) for s in sorted({e, d[0]})] + [1],
               xticklabels=[names[s] for s in sorted({e, d[0]})] + ["1"], yticks=[0.5, 1], yticklabels=[r"\frac12", "1"], over=0.09)
        c.label((1.09, 0), r"\frac1p", pos="above", size="footnotesize", gap=3)
        c.label((0, 1.09), r"\frac1q", pos="right", size="footnotesize", gap=4)
        c.path([(0, 1), (1, 1), (1, 0)], color="muted", width=0.4)
        top = 1 - F(n - 1, n + 1)
        c.path([(float(top), 1), (1, 0)], color="ink", width=0.9)
        c.path([(float(e), 0), (float(e), 1)], color="ink", width=0.7, dash="dashed")
        c.path([(0, 0.5), (float(d[0]), 0.5), (float(d[0]), 0)], color="muted", width=0.4, dash="dotted")
        c.point((float(d[0]), 0.5), r=2.4)
        c.caption = f"$n = {n}$"
