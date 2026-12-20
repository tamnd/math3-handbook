"""N7, Chapter 5, fig:omap-closed-graph. The proof of the closed graph theorem, drawn in the plane X x Y.

The graph of T is the closed subspace {(x, Tx)}, here the line y = 1.5 x. Points (x_n, T x_n) of the graph that
converge in X x Y have their limit on the graph. The projection Pi(x, Tx) = x maps the graph one to one onto X, and
the bounded inverse theorem makes its inverse x -> (x, Tx) bounded. The program checks that the points lie on the
line and that their distances to the limit shrink.
"""

from mhb.figlib import figure

S = 1.5
X0 = 1.2
XS = [X0 - 0.8 * 0.6 ** k for k in range(5)]
PTS = [(x, S * x) for x in XS]
for x, y in PTS:
    assert abs(y - S * x) < 1e-12
d = [abs(x - X0) for x in XS]
assert all(d[k + 1] < d[k] for k in range(len(d) - 1))

ALT = ("The plane X times Y, with X as the horizontal axis and Y as the vertical axis. A line through the origin, "
       "labelled Gamma T, is the graph of T. Dots on the line move toward a point (x, Tx) on it. A dashed arrow "
       "labelled Pi goes straight down from (x, Tx) to the point x on the horizontal axis.")


@figure("n7-omap-closed-graph", size=(2.6, 2.0), aspect="equal", alt=ALT)
def closed_graph(c):
    c.view(-0.6, 2.2, -0.5, 2.6)
    c.arrow((-0.5, 0), (2.1, 0), color="ink", width=0.6)
    c.arrow((0, -0.4), (0, 2.5), color="ink", width=0.6)
    c.label((2.1, 0), "X", pos="below", size="footnotesize", gap=2)
    c.label((0, 2.5), "Y", pos="left", size="footnotesize", gap=2)
    c.line((-0.3, -0.45), (1.6, 2.4), color="series1", width=0.9)
    c.label((1.55, 2.33), r"\Gamma_T", pos="right", size="footnotesize", color="series1", gap=3)
    for p in PTS[:-1]:
        c.point(p, r=1.2, color="series2")
    c.label(PTS[0], "(x_n, T x_n)", pos="right", size="scriptsize", color="series2", gap=3)
    c.point((X0, S * X0), r=1.6, color="series3")
    c.label((X0, S * X0), "(x, Tx)", pos="right", size="scriptsize", color="series3", gap=3)
    c.arrow((X0, S * X0 - 0.08), (X0, 0.06), color="muted", width=0.6, dash="dashed", label=r"\Pi", pos="right",
            at=0.5)
    c.point((X0, 0), r=1.4)
    c.label((X0, 0), "x", pos="below", size="scriptsize", gap=3)
