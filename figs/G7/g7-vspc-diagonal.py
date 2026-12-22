"""G7, Chapter 12, fig:vspc-diagonal. The set Gamma_12 in the plane X_1 x X_2 for the gluings s = 1/t and s = t.

The first set is the hyperbola ts = 1, which is closed. The second one is the line s = t without the point (0, 0).
"""

from mhb.figlib import FULL, figure

L = 2.0
branch = [(t, 1 / t) for t in (0.5 * 4 ** (i / 60) for i in range(61))]
assert all(abs(t * s - 1) < 1e-12 and max(t, s) <= L + 1e-9 for t, s in branch)

ALT = ("Two coordinate planes with the axes t and s. On the left is the hyperbola ts = 1 with its two branches. On the right is "
       "the diagonal line s = t with a gap at the origin, and the gap is labelled (o_1, o_2).")


@figure("g7-vspc-diagonal", size=(FULL, 2.2), panels=2, alt=ALT)
def diagonal(a, b):
    for c in (a, b):
        c.arrow((-L, 0), (L + 0.2, 0), color="muted", width=0.5)
        c.arrow((0, -L), (0, L + 0.2), color="muted", width=0.5)
        c.label((L + 0.2, 0), "t", pos="right", size="footnotesize")
        c.label((0, L + 0.2), "s", pos="above", size="footnotesize")
    a.curve(branch)
    a.curve([(-t, -s) for t, s in branch])
    a.label((1, 1), "ts = 1", pos="above right", size="footnotesize")
    b.curve([(-L, -L), (L, L)])
    b.point((0, 0), "(o_1, o_2)", pos="below right", color="accent", lcolor="ink", hollow=True, r=2.4, size="footnotesize")
    b.label((1.2, 1.2), r"s = t \ne 0", pos="below right", size="footnotesize")
