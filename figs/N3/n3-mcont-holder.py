"""N3, Chapter 5, fig:mcont-holder.

The graphs of x^(1/4), x^(1/2) and x on [0, 1]. The function x^α with 0 < α <= 1 satisfies
|x^α - y^α| <= |x - y|^α, so it is Hölder continuous with exponent α. The smaller α is, the steeper the graph
leaves 0.

The method: the program checks the inequality |x^α - y^α| <= |x - y|^α on a grid of pairs for the three exponents.
"""

from mhb.figlib import FULL, figure

GRID = [k / 60 for k in range(61)]
for a in (0.25, 0.5, 1.0):
    for x in GRID:
        for y in GRID:
            assert abs(x ** a - y ** a) <= abs(x - y) ** a + 1e-12
ALT = ("Three increasing graphs on [0, 1] from (0, 0) to (1, 1): the straight line y = x, the square root above it, "
       "and the fourth root above both, which rises almost vertically at 0.")


@figure("n3-mcont-holder", size=(FULL * 0.6, 2.2), alt=ALT)
def hol(c):
    c.view(-0.15, 1.35, -0.15, 1.2)
    c.axes(0, 1.08, 0, 1.08, xticks=(1,), yticks=(1,), over=0.05)
    for a, col, lab, x in ((1.0, "series1", "x", 0.75), (0.5, "series2", r"x^{1/2}", 0.45),
                           (0.25, "series3", r"x^{1/4}", 0.08)):
        c.function(lambda t, a=a: t ** a, 0, 1, n=400, color=col)
        c.label((x, x ** a), lab, pos={1.0: "below right", 0.5: "below right", 0.25: "above left"}[a], size="footnotesize", color=col)
