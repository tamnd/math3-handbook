"""S15, Chapter 11, fig:vieta-signs-graphs (04-vieta-signs.md).

Three upward parabolas: x^2 - 5x + 4 (roots 1, 4), x^2 + 5x + 4 (roots -4, -1), x^2 - 2x - 3 (roots -1, 3). The roots
are marked in the accent colour and the y-intercept c in ink.
"""
from mhb.figlib import FULL, figure

CASES = [((1, -5, 4), (1, 4), "two positive roots"), ((1, 5, 4), (-4, -1), "two negative roots"),
         ((1, -2, -3), (-1, 3), "opposite signs")]
for (a, b, c), rts, _ in CASES:
    assert all(a * x * x + b * x + c == 0 for x in rts)


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-vieta-signs-graphs", size=(FULL, 2.0), panels=3, share=True, aspect="auto", alt="Three panels with upward parabolas. In the first both crossings of the x-axis are to the right of 0; in the second both are to the left of 0; in the third the parabola meets the y-axis below 0 and crosses the x-axis once on each side of 0.")
def signs(*panels):
    for p, ((a, b, c), rts, cap) in zip(panels, CASES):
        halo_axes(p, -5.5, 5.5, -5, 8, xticks=[-4, -2, 2, 4], yticks=[-4, 4], grid=True)
        p.function(lambda x, a=a, b=b, c=c: a * x * x + b * x + c, -5.5, 5.5, color="ink", ymax=8.5)
        for x in rts:
            p.point((x, 0), color="accent")
        p.point((0, c), color="ink", hollow=True)
        p.caption = cap
