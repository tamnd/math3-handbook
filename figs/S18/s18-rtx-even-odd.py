"""S18, Chapter 2, fig:rtx-even-odd (02-rtx-nth-roots.md).

(a) y = x^2 and y = x^4 with the line y = c, c = 3: each meets it twice, at x = ±c^(1/2) and x = ±c^(1/4).
(b) y = x^3 and y = x^5 with y = c and y = -c: each meets each line once.
"""
from mhb.figlib import FULL, figure

C = 3.0
for n in (2, 4):
    r = C ** (1 / n)
    assert abs(r ** n - C) < 1e-12 and abs((-r) ** n - C) < 1e-12
for n in (3, 5):
    r = C ** (1 / n)
    assert abs(r ** n - C) < 1e-12 and abs((-r) ** n + C) < 1e-12


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-rtx-even-odd", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt="Left: the curves y = x squared and y = x to the fourth, both U-shaped, each meet the horizontal line y = 3 at two points, one on each side of the y-axis. Right: the curves y = x cubed and y = x to the fifth rise from left to right; each meets the line y = 3 once and the line y = -3 once.")
def even_odd(a, b):
    halo_axes(a, -2.2, 2.2, -0.6, 5, xticks=[-1, 1], yticks=[1, 3])
    a.function(lambda x: x ** 2, -2.2, 2.2, ymax=4.9, color="accent")
    a.function(lambda x: x ** 4, -1.48, 1.48, ymax=4.9, color="ink")
    a.segment((-2.15, C), (2.15, C), color="muted", dash="dashed")
    for n, col in ((2, "accent"), (4, "ink")):
        r = C ** (1 / n)
        a.points([(r, C), (-r, C)], color=col)
    a.label((2.05, 4.3), "x^2", pos="right", color="accent")
    a.label((1.45, 4.6), "x^4", pos="left", color="ink")
    a.label((0.2, C), "y = 3", pos="above right", color="muted")  # between the axis and x^4
    a.caption = "even powers: two solutions"
    halo_axes(b, -1.9, 1.9, -5, 5, xticks=[-1, 1], yticks=[-3, 3])
    b.function(lambda x: x ** 3, -1.7, 1.7, ymax=4.9, color="accent")
    b.function(lambda x: x ** 5, -1.38, 1.38, ymax=4.9, color="ink")
    for s in (1, -1):
        b.segment((-1.85, s * C), (1.85, s * C), color="muted", dash="dashed")
        for n, col in ((3, "accent"), (5, "ink")):
            b.point((s * C ** (1 / n), s * C), color=col)
    b.label((1.69, 4.9), "x^3", pos="right", color="accent")
    b.label((1.37, 4.9), "x^5", pos="left", color="ink")
    b.caption = "odd powers: one solution"
