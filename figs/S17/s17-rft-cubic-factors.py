"""S17, Chapter 8, fig:rft-cubic-factors (02-rft-factor.md).

y = x^3 - 6x^2 + 11x - 6 = (x - 1)(x - 2)(x - 3): each root a gives the factor x - a.
"""
from mhb.figlib import WIDE, figure

p = lambda x: x**3 - 6 * x**2 + 11 * x - 6
for x in range(-4, 8):
    assert p(x) == (x - 1) * (x - 2) * (x - 3)


@figure("s17-rft-cubic-factors", size=(WIDE, 2.6), aspect="auto", alt="The graph of x cubed minus 6x squared plus 11x minus 6. It crosses the x-axis at 1, 2 and 3, and under these points the factors x minus 1, x minus 2 and x minus 3 are written.")
def cubic(c):
    c.axes(0, 4, -2.2, 2.2, xticks=[], yticks=[-1, 1], grid=True)
    c.function(p, 0.45, 3.55, color="series1", ymax=2.2)
    for a in (1, 2, 3):
        c.point((a, 0), color="ink", r=2.0)
        c.label((a, 0), str(a), pos="above left" if a != 2 else "above right", size="footnotesize")
        c.label((a, -1.6), f"x - {a}", pos="center", size="footnotesize", color="muted")
