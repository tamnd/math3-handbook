"""S17, Chapter 10, fig:pgr-mult (02-pgr-multiplicity.md).

y = (x + 1)(x - 1)^k for k = 1, 2, 3, near the root 1.
"""
from mhb.figlib import FULL, figure

g = lambda k: (lambda x: (x + 1) * (x - 1) ** k)
assert g(2)(0.9) > 0 and g(2)(1.1) > 0 and g(3)(0.9) < 0 < g(3)(1.1)


@figure("s17-pgr-mult", size=(FULL, 2.3), panels=3, share=False, aspect="auto", alt="Three graphs, each crossing the x-axis at -1. Left: the graph crosses the axis at 1 at an angle. Middle: the graph comes down to the axis at 1, touches it and goes back up. Right: the graph crosses the axis at 1 and is flat there.")
def mult(a, b, c):
    for p, k in zip((a, b, c), (1, 2, 3)):
        p.axes(-1.6, 2.2, -2, 2.4, xticks=[-1, 1], yticks=[1])
        p.function(g(k), -1.5, 2.1, n=300, ymax=2.4, color="accent")
        p.point((1, 0), color="accent")
        p.caption = f"$k = {k}$"
