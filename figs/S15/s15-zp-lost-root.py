"""S15, Chapter 6, fig:zp-lost-root (03-zp-pitfalls.md).

The graphs of y = x^2 and y = 3x meet at two points, (0, 0) and (3, 9), so x^2 = 3x has the two roots 0 and 3.
Division by x keeps only 3. The program checks the two meeting points and that there are no others (the
difference x^2 - 3x = x(x - 3) changes sign only at 0 and 3).
"""

from mhb.figlib import HALF, figure

meet = [(0, 0), (3, 9)]
assert all(x * x == 3 * x == y for x, y in meet)
xs = [k / 50 for k in range(-100, 250)]
assert all(x * x - 3 * x == x * (x - 3) or abs(x * x - 3 * x - x * (x - 3)) < 1e-12 for x in xs)
assert [x for x in xs if abs(x * x - 3 * x) < 1e-12] == [0, 3]


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-zp-lost-root", size=(HALF, 2.6), aspect="auto", alt="A parabola y = x squared and a straight line y = 3x through the origin. They meet at the origin and at the point (3, 9). The point at the origin is the root that division by x loses.")
def lost_root(c):
    # The line y = 3x runs through the corner below left of the origin, so there is no "0" label there.
    halo_axes(c, -1.8, 4.2, -2, 12, xticks=[-1, 1, 2, 3, 4], yticks=[3, 6, 9], grid=True, zero="")
    c.function(lambda x: x * x, -1.7, 3.45, color="ink")
    c.function(lambda x: 3 * x, -0.66, 4.0, color="accent")
    c.helper((3, 0), (3, 9))
    c.point((3, 9), "(3, 9)", pos="left", color="accent")
    c.point((0, 0), color="accent", r=2.4)
    c.label((-1.5, 2.25), "y = x^2", pos="above right", size="footnotesize")
    c.label((4.0, 12), "y = 3x", pos="left", size="footnotesize", color="accent")
