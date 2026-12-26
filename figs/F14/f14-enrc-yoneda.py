"""F14, Chapter 7, fig:enrc-yoneda. The points 0, 1, 4, 6 of the line as functions, and the distance from 1 to 6.

The program checks the formula of the corollary for all pairs of the four points.
"""

from mhb.figlib import FULL, figure, style

X = (0, 1, 4, 6)
d = lambda x, y: abs(x - y)
gap = {(x, y): [max(d(z, y) - d(z, x), 0) for z in X] for x in X for y in X}
assert all(max(g) == d(x, y) for (x, y), g in gap.items())
assert gap[1, 6] == [5, 5, 0, 0]
A, B = -0.7, 6.7

ALT = ("Axes with z from 0 to 6 and the distance from 0 to 6. Four graphs in the shape of a V touch the axis at 0, 1, 4 "
       "and 6 and have the labels p = 0, p = 1, p = 4 and p = 6 at the right end. Two vertical bars join the graph of "
       "p = 1 to the graph of p = 6. The bar at z = 0 goes from height 1 to height 6 and the bar at z = 1 from height 0 "
       "to height 5. Both have the label 5.")


@figure("f14-enrc-yoneda", size=(FULL, 2.7), aspect="auto", alt=ALT)
def yoneda(c):
    c.view(-1.25, 7.75, -0.8, 7.2)
    c.axes(-1.0, 7.0, 0, 6.8, xlabel="z", ylabel="d(z, p)", xticks=X, yticks=(1, 5, 6), xticklabels=[str(x) for x in X],
           origin=(-1.0, 0.0), over=0.1)
    for i, p in enumerate(X):
        col = f"series{i + 1}"
        c.path([(A, d(A, p)), (p, 0), (B, d(B, p))], color=col, width=style.CURVE)
        c.label((B, d(B, p)), f"p = {p}", pos="right", size="footnotesize", color=col)
    for z in (0, 1):
        lo, hi = d(z, 1), d(z, 6)
        assert hi - lo == 5
        c.path([(z, lo), (z, hi)], color="ink", width=2.0)
        c.point((z, lo), r=2.0)
        c.point((z, hi), r=2.0)
        c.label((z, 2.6 if z else 3.0), "5", pos="right" if z else "left", size="small", halo=True, gap=4)
