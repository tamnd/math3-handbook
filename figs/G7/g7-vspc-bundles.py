"""G7, Chapter 12, fig:vspc-bundles. One section of O(1) and one of O(2) on P^1, on both pages.

The program checks the rule s_0(t) = t^d s_1(1/t).
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

ROWS = ((1, lambda t: 1 - t, lambda s: s - 1, "1 - t", "s - 1"),
        (2, lambda t: t - t * t, lambda s: s - 1, "t - t^2", "s - 1"))
for d, s0, s1, _, _ in ROWS:
    for n in range(1, 9):
        assert s0(F(n, 3)) == F(n, 3) ** d * s1(F(3, n))
X0, X1, Y = -1.2, 2.2, 1.3

ALT = ("Four graphs in two rows. The left column is the page with the coordinate t, and the right one is the page with the "
       "coordinate s. Above, for O(1), the lines 1 - t and s - 1 have their zeros at 1. Below, for O(2), the parabola t - t^2 "
       "has the zeros 0 and 1, and the line s - 1 has the zero 1.")


@figure("g7-vspc-bundles", size=(FULL, 3.1), panels=4, cols=2, alt=ALT)
def bundles(*cs):
    for r, (d, s0, s1, n0, n1) in enumerate(ROWS):
        for k, (g, name, x) in enumerate(((s0, n0, "t"), (s1, n1, "s"))):
            c = cs[2 * r + k]
            c.view(X0 - 0.9, X1 + 0.5, -Y - 0.15, Y + 0.25)
            c.arrow((X0, 0), (X1 + 0.15, 0), color="ink", width=0.5)
            c.label((X1 + 0.15, 0), x, pos="right", size="footnotesize")
            c.segment((0, -Y), (0, Y), color="muted", width=0.4)
            pts = [(X0 + (X1 - X0) * i / 170, g(X0 + (X1 - X0) * i / 170)) for i in range(171)]
            c.curve([p for p in pts if abs(p[1]) <= Y])
            c.label((1.35, 0.95 if k == 0 else -0.95), f"s_{k} = {name}", pos="center", size="footnotesize", halo=True)
            for z in (0, 1):
                if g(z) == 0:
                    c.point((z, 0), str(z), pos="below" if z else "below right", color="ink", size="footnotesize", gap=5)
            if k == 0:
                c.label((X0 - 0.1, 0.9), rf"\mathcal{{O}}({d})", pos="left", size="footnotesize")
