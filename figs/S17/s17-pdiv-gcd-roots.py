"""S17, Chapter 7, fig:pdiv-gcd-roots (05-pdiv-gcd.md).

y = p(x) = x^3 - 2x^2 - 5x + 6 = (x - 1)(x + 2)(x - 3) and y = s(x) = x^3 - 6x^2 + 11x - 6 = (x - 1)(x - 2)(x - 3).
They have the common roots 1 and 3, the roots of their greatest common divisor x^2 - 4x + 3 (dashed).
"""
from mhb.figlib import WIDE, figure

p = lambda x: x**3 - 2 * x**2 - 5 * x + 6
s = lambda x: x**3 - 6 * x**2 + 11 * x - 6
g = lambda x: x * x - 4 * x + 3
for x in range(-5, 6):
    assert p(x) == (x - 1) * (x + 2) * (x - 3) and s(x) == (x - 1) * (x - 2) * (x - 3)
    assert p(x) == g(x) * (x + 2) and s(x) == g(x) * (x - 2)


@figure("s17-pdiv-gcd-roots", size=(WIDE, 2.8), aspect="auto", alt="The graphs of two cubics and, dashed, of the parabola x squared minus 4x plus 3. The first cubic crosses the x-axis at minus 2, 1 and 3; the second at 1, 2 and 3. All three graphs pass through the points 1 and 3 on the x-axis, which are marked.")
def roots(c):
    c.axes(-3, 4.5, -8, 10, xticks=[-2, -1, 1, 2, 3, 4], yticks=[-6, -3, 3, 6, 9], grid=True,
           xticklabels=["", "-1", "1", "", "", "4"])
    for x, pos in ((-2, "below right"), (2, "above right"), (3, "below right")):
        c.label((x, 0), f"{x}", pos=pos, size="footnotesize", gap=2.6)
    c.function(p, -2.6, 4.2, color="series1", ymax=10)
    c.function(s, -0.2, 4.2, color="series2", ymax=10)
    c.function(g, -0.7, 4.5, color="ink", dash="dashed", width=0.7, ymax=10)
    for x in (1, 3):
        c.point((x, 0), color="ink", r=2.4)
    c.label((-2.3, p(-2.3)), "p(x)", pos="left", size="footnotesize", color="series1")
    c.label((0.3, s(0.3)), "s(x)", pos="right", size="footnotesize", color="series2")
    c.label((4.5, g(4.5)), "x^2 - 4x + 3", pos="right", size="footnotesize")
