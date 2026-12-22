"""S17, Chapter 10, fig:pgr-zoom (01-pgr-ends.md).

p(x) = (x + 1)(x - 2)(x - 3) = x^3 - 4x^2 + x + 6 (solid) against x^3 (dashed).
(a) Window [-2, 4] x [-10, 10]. (b) Window [-40, 40], values in thousands.
"""
from mhb.figlib import FULL, figure

p = lambda x: (x + 1) * (x - 2) * (x - 3)
for x in range(-5, 6):
    assert p(x) == x ** 3 - 4 * x ** 2 + x + 6


@figure("s17-pgr-zoom", size=(FULL, 2.8), panels=2, share=False, aspect="auto", alt="Left: near the origin the solid cubic crosses the x-axis at -1, 2 and 3 while the dashed curve y = x cubed passes through the origin; they look different. Right: in a window from -40 to 40 with the values in thousands, the solid and the dashed curves almost lie on top of each other.")
def zoom(a, b):
    a.axes(-2, 4, -10, 10, xticks=[1, 2, 3], yticks=[-5, 5], halo=True)
    a.function(lambda x: x ** 3, -2, 4, ymax=10, color="ink", dash="dashed")
    a.function(p, -2, 4, ymax=10, color="accent")
    a.point((-1, 0), "-1", pos="above left", color="accent", size="footnotesize")
    a.label((2.1, 9.3), "y = x^3", pos="left", size="footnotesize")
    a.caption = "near the origin"
    b.axes(-40, 40, -64, 64, xticks=[-40, -20, 20], yticks=[-50, 50], ylabel="y/1000", over=4, xticklabels=["-40", "", "20"], halo=True)
    b.label((-20, 0), "-20", pos="above", size="footnotesize", gap=2.6)
    b.function(lambda x: x ** 3 / 1000, -40, 40, color="ink", dash="dashed")
    b.function(lambda x: p(x) / 1000, -39, 40, color="accent")
    b.caption = "far away"
