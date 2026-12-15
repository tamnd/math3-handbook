"""S15, Chapter 2, fig:surd-graph.

The graph of y = sqrt(x) for 0 <= x <= 10, with the points (1, 1), (4, 2), (9, 3), and the values sqrt(2), sqrt(3)
read off at x = 2 and x = 3.
"""
import math

from mhb.figlib import WIDE, figure, style

assert all(math.isqrt(n * n) == n for n in (1, 2, 3))
assert 1 < math.sqrt(2) < math.sqrt(3) < 2


@figure("s15-surd-graph", size=(WIDE, 1.75), alt="The curve y equals root x rises from the origin through (1, 1), (4, 2) and (9, 3), more and more slowly. Dashed lines at x = 2 and x = 3 meet the curve at heights 1.41 and 1.73.")
def graph(c):
    c.axes(0, 10.6, 0, 3.6, xticks=range(1, 11), yticks=[1, 2, 3])
    c.function(math.sqrt, 0, 10.4, n=300, color="accent")
    for n in (1, 4, 9):
        c.point((n, math.sqrt(n)), f"({n},{int(math.sqrt(n))})", pos="below right" if n == 1 else "above left", color="accent", size="scriptsize")
    for n in (2, 3):
        y = math.sqrt(n)
        c.segment((n, 0), (n, y), color="muted", width=style.CONSTR, dash="dashed")
        c.segment((0, y), (n, y), color="muted", width=style.CONSTR, dash="dashed")
    c.label((2.6, 1.15), r"\sqrt{2}", pos="center", size="scriptsize", color="muted")
    c.label((3.55, 1.6), r"\sqrt{3}", pos="center", size="scriptsize", color="muted")
