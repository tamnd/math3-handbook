"""S15, Chapter 6, fig:zp-cubic (05-zp-higher.md).

The graph of y = x^3 - 4x = x(x - 2)(x + 2). It meets the x-axis at three points, -2, 0 and 2, one for each factor.
The program checks the factorization and the roots.
"""

from mhb.figlib import HALF, figure


def f(x):
    return x ** 3 - 4 * x


assert all(abs(f(x / 7) - (x / 7) * (x / 7 - 2) * (x / 7 + 2)) < 1e-12 for x in range(-30, 30))
assert f(-2) == f(0) == f(2) == 0


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-zp-cubic", size=(HALF, 2.5), aspect="auto", alt="A curve that rises, falls and rises again. It crosses the x-axis three times, at -2, 0 and 2, marked with dots.")
def cubic(c):
    # The curve runs through the ticks at -2 and 2, so these labels sit below right of their ticks, off the curve.
    halo_axes(c, -3, 3, -6, 6, xticks=[-2, -1, 1, 2], yticks=[-4, -2, 2, 4], grid=True,
              xticklabels=["", "-1", "1", ""])
    for x in (-2, 2):
        c.label((x, 0), str(x), pos="below right", size="footnotesize", gap=2.6)
    c.function(f, -2.6, 2.6, ymax=6, color="ink")
    for x, pos in ((-2, "above left"), (0, "below left"), (2, "below right")):
        c.point((x, 0), color="accent")
    c.label((2.35, 5.0), "y = x^3 - 4x", pos="left", size="footnotesize")
