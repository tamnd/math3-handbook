"""S17, Chapter 10, fig:pgr-signs (03-pgr-signs.md).

y = (x + 2)(x - 1)^2 (x - 3) and its sign chart + - - + with marks at -2, 1, 3.
"""
from mhb.figlib import figure

p = lambda x: (x + 2) * (x - 1) ** 2 * (x - 3)
assert p(0) == -6 and p(-3) > 0 and p(-1) < 0 and p(2) < 0 and p(4) > 0
assert min(p(-2 + k / 100) for k in range(300)) > -16.4


@figure("s17-pgr-signs", size=(4.2, 3.6), aspect="auto", alt="The graph of y = (x + 2)(x - 1) squared (x - 3) crosses the x-axis at -2, dips to about -16, rises to touch the axis at 1, dips again below the axis and crosses at 3. Under it a sign chart shows plus, minus, minus and plus on the four intervals cut by -2, 1 and 3.")
def signs(a):
    a.axes(-3, 4, -18, 18, xticks=[-2, 1, 3], yticks=[-10, 10])
    a.function(p, -2.9, 3.9, n=400, ymax=18, color="accent")
    a.point((0, -6), "-6", pos="right", size="footnotesize")
    y = -26
    a.segment((-3, y), (4, y), color="ink")
    for r in (-2, 1, 3):
        a.segment((r, y - 1.2), (r, y + 1.2), color="ink")
        a.label((r, y - 1.2), f"{r}", pos="below", size="footnotesize")
        a.segment((r, y + 1.2), (r, -0.3), color="muted", dash="dotted")
    for x, s in ((-2.5, "+"), (-0.5, "-"), (2, "-"), (3.5, "+")):
        a.label((x, y), s, pos="above", color="accent")
