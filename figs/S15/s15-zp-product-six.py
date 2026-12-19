"""S15, Chapter 6, fig:zp-product-six (03-zp-pitfalls.md).

The graph of y = (x - 2)(x + 3) and the line y = 6 meet where (x - 2)(x + 3) = 6, at x = -4 and x = 3. The wrong
answer x = 8 (from x - 2 = 6) gives y = 66, far above the line. The program checks these values.
"""

from mhb.figlib import HALF, figure


def f(x):
    return (x - 2) * (x + 3)


assert f(-4) == 6 and f(3) == 6 and f(8) == 66
assert all(abs(f(x / 9) - 6 - (x / 9 + 4) * (x / 9 - 3)) < 1e-12 for x in range(-60, 60))


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-zp-product-six", size=(HALF, 2.6), aspect="auto", alt="A parabola y = (x - 2)(x + 3) and the horizontal line y = 6. They meet at x = -4 and at x = 3. The parabola crosses the x-axis at -3 and 2.")
def product_six(c):
    # The curve runs through the ticks at -3 and 2, so these labels sit beside their ticks, off the curve.
    # The label -4 moves left too, so that it stays clear of the label -3.
    halo_axes(c, -5.5, 4.5, -7.5, 12, xticks=[-4, -3, -2, -1, 1, 2, 3, 4], yticks=[-4, 4, 8], grid=True,
              xticklabels=["", "", "-2", "-1", "1", "", "3", "4"])
    c.label((-4, 0), "-4", pos="below left", size="footnotesize", gap=2.6)
    c.label((-3, 0), "-3", pos="below left", size="footnotesize", gap=2.6)
    c.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    c.function(f, -5.3, 4.2, ymax=12, color="ink")
    c.segment((-5.5, 6), (4.5, 6), color="accent")
    for x in (-4, 3):
        c.helper((x, 0), (x, 6))
        c.point((x, 6), color="accent")
    c.label((4.5, 6), "y = 6", pos="above left", size="footnotesize", color="accent")
    c.label((-4.3, 10.5), "y = (x - 2)(x + 3)", pos="right", size="footnotesize")
