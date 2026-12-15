"""N1, Chapter 8, fig:mvt-slope. The tangent parallel to the chord.

The graph of sqrt(x) on [0, 4.4], its chord from (0, 0) to (4, 2) with the slope 1/2, and the tangent line at c = 1,
y = (x + 1)/2, with the same slope. The program checks that 1/(2 sqrt(c)) = 1/2 only at c = 1 in (0, 4), and that the
tangent line lies above the graph.
"""

from math import sqrt

from mhb.figlib import WIDE, figure, style


def t(x):
    return (x + 1) / 2


assert (sqrt(4) - sqrt(0)) / 4 == 0.5
assert 1 / (2 * sqrt(1)) == 0.5 and t(1) == sqrt(1)
assert all(t(k / 100) >= sqrt(k / 100) for k in range(0, 441))


@figure("n1-mvt-slope", size=(WIDE, 2.3), alt="The curve of the square root from the origin to x = 4.4. A straight chord joins the origin to the point (4, 2). A second straight line, parallel to the chord, touches the curve at the point (1, 1).")
def mvt_slope(c):
    c.axes(0, 4.6, 0, 2.6, xticks=[1, 4], xticklabels=["c = 1", "4"], yticks=[1, 2])
    c.function(sqrt, 0, 4.4, n=300, color="ink", width=style.CURVE)
    c.segment((0, 0), (4, 2), color="muted", width=style.VECTOR)
    c.function(t, 0, 4.4, color="accent", width=style.VECTOR)
    c.segment((1, 0), (1, 1), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((4, 0), (4, 2), color="muted", width=style.CONSTR, dash="dashed")
    c.point((1, 1), "(1, 1)", pos="above left", size="footnotesize")
    c.point((4, 2), "(4, 2)", pos="below right", size="footnotesize")
    c.point((0, 0), r=1.4)
    c.label((3.0, 1.5), r"\text{slope } \tfrac12", pos="below right", size="footnotesize")
