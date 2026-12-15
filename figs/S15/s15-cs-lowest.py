"""S15, Chapter 7, fig:cs-lowest (05-cs-least-value.md).

The graph of y = x^2 - 6x + 11 = (x - 3)^2 + 2 up to the height 8.3, its lowest point (3, 2), the dashed mirror line
x = 3, and two pairs of points at equal heights: (2, 3), (4, 3) and (1, 6), (5, 6).
"""
from mhb.figlib import WIDE, figure

p = lambda x: x * x - 6 * x + 11
assert p(3) == 2 and p(2) == p(4) == 3 and p(1) == p(5) == 6


@figure("s15-cs-lowest", size=(WIDE, 2.4), aspect="auto", alt="A cup-shaped graph with its lowest point at (3, 2), marked. A dashed vertical line passes through x = 3. Dashed horizontal segments join the points (2, 3) and (4, 3), and the points (1, 6) and (5, 6), which lie at equal heights on the two sides of the line.")
def lowest(c):
    c.axes(-0.5, 6.5, -0.5, 8.5, xticks=[1, 2, 3, 4, 5, 6], yticks=[2, 3, 6], grid=True)
    x0, x1 = 3 - 6.3 ** 0.5, 3 + 6.3 ** 0.5
    xs = [x0 + (x1 - x0) * k / 200 for k in range(201)]
    c.curve([(x, p(x)) for x in xs], color="ink")
    c.segment((3, 0), (3, 8.2), color="muted", dash="dashed")
    for u, v in [(2, 4), (1, 5)]:
        c.segment((u, p(u)), (v, p(v)), color="muted", dash="dashed")
        c.point((u, p(u)), color="ink")
        c.point((v, p(v)), color="ink")
    c.point((3, 2), "(3, 2)", pos="below right", color="accent")
    c.label((3, 8.2), "x = 3", pos="right", size="footnotesize", color="muted")
    c.label((4.75, 4.5), "y = (x - 3)^2 + 2", pos="right", size="footnotesize")
