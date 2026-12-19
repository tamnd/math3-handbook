"""S15, Chapter 6, fig:zp-extra-root (03-zp-pitfalls.md).

The equation x = sqrt(2x + 3) and the squared equation x^2 = 2x + 3. The upper curve y = sqrt(2x + 3) meets the line
y = x only at (3, 3). The squared equation also holds where the line meets the lower curve y = -sqrt(2x + 3), at
(-1, -1): this is the root that squaring adds. The program checks both points and the squared equation.
"""

from math import sqrt

from mhb.figlib import HALF, figure

assert sqrt(2 * 3 + 3) == 3 and -sqrt(2 * (-1) + 3) == -1
assert all(x * x == 2 * x + 3 for x in (3, -1))
X0 = -1.5


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s15-zp-extra-root", size=(HALF, 2.6), alt="The line y = x and two half curves that start at x = -1.5: the upper half y = square root of (2x + 3) and the lower half y = minus that root, dashed. The line meets the upper half at (3, 3), a solid dot, and the lower half at (-1, -1), a hollow dot.")
def extra_root(c):
    # The line y = x runs below left of the origin, so the label 0 sits below right of it.
    halo_axes(c, -2, 4.5, -3.2, 4, xticks=[-1, 1, 2, 3, 4], yticks=[-3, -2, -1, 1, 2, 3], grid=True, zero="")
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    xs = [X0 + (4.3 - X0) * k / 200 for k in range(201)]
    c.curve([(x, sqrt(max(2 * x + 3, 0))) for x in xs], color="ink")
    c.curve([(x, -sqrt(max(2 * x + 3, 0))) for x in xs], color="muted", dash="dashed")
    c.segment((-2, -2), (4, 4), color="accent")
    c.point((3, 3), "(3, 3)", pos="below right", color="accent")
    c.point((-1, -1), "(-1, -1)", pos="left", color="accent", hollow=True)
    c.label((1.6, 3.35), r"y = \sqrt{2x + 3}", pos="center", size="footnotesize")
    c.label((3.3, -2.35), r"y = -\sqrt{2x + 3}", pos="center", size="footnotesize", color="muted")
    c.label((4, 4), "y = x", pos="left", size="footnotesize", color="accent")
