"""S18, Chapter 3, fig:rexp-opening (index.md).

The points (p/q, 2^(p/q)) for the fractions between 0 and 2 with q <= 6, and a dashed line at x = sqrt 2 with no
point on it. The nearest fractions 7/5 and 3/2 are in the accent, with their heights marked on the y-axis.
"""
import math
from fractions import Fraction

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
fracs = sorted({Fraction(p, q) for q in range(1, 7) for p in range(0, 2 * q + 1)})
assert len(fracs) == 25 and fracs[0] == 0 and fracs[-1] == 2
below = max(r for r in fracs if r < R2)
above = min(r for r in fracs if r > R2)
assert below == Fraction(7, 5) and above == Fraction(3, 2)
lo, hi = 2 ** 1.4, 2 ** 1.5
assert 2.63 < lo < 2.64 and 2.82 < hi < 2.83


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw, halo=True)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("s18-rexp-opening", size=(FULL, 2.5), aspect="auto", alt="Dots at the points (r, 2 to the r) for the fractions r between 0 and 2 with denominator at most 6. They rise from (0, 1) to (2, 4). A dashed vertical line at the square root of 2 has no dot on it; the dots at 1.4 and 1.5 on both sides of it are highlighted, with heights about 2.64 and 2.83.")
def opening(c):
    halo_axes(c, -0.1, 2.25, -0.2, 4.4, xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3, 4])
    c.segment((R2, 0), (R2, 4.2), color="muted", dash="dashed")
    c.label((R2, 4.2), r"x = \sqrt{2}", pos="above", color="muted")
    for r in fracs:
        if r in (below, above):
            continue
        c.point((float(r), 2 ** float(r)), color="ink")
    # a dot is above right of 2^{1.5}, so that label goes below right
    for r, pos in ((below, "above left"), (above, "below right")):
        x, y = float(r), 2 ** float(r)
        c.segment((0, y), (x, y), color="accent", dash="dotted")
        c.point((x, y), color="accent", label=f"2^{{{float(r):g}}}", pos=pos)
