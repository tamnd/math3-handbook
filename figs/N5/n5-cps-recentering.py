"""N5, Chapter 2, fig:cps-recentering.

The disc |z| < 1 of sum z^n = 1/(1 - z), the disc |z + 1/2| < 1/2 that the recentering theorem promises about
b = -1/2, and the true disc |z + 1/2| < 3/2 of the series about b. The unit circle and the large circle pass
through the pole 1, and the small circle touches the unit circle at -1.

The method: the program computes the coefficients (2/3)^{k+1} of the series about b from the double series of the
theorem, checks them, and checks the radius 3/2 by the root test.
"""

import math

from mhb.figlib import WIDE, figure

B = -0.5
COEF = [sum(math.comb(n, k) * B ** (n - k) for n in range(k, 400)) for k in range(12)]
assert all(abs(c - (2 / 3) ** (k + 1)) < 1e-9 for k, c in enumerate(COEF))
assert abs(((2 / 3) ** 201) ** (-1 / 200) - 1.5) < 0.01
R_OLD, R_PROMISED, R_TRUE = 1.0, 1.0 - abs(B), abs(1 - B)
assert (R_PROMISED, R_TRUE) == (0.5, 1.5)
assert abs(abs(1 - B) - R_TRUE) < 1e-15 and abs(abs(-1 - B) - R_PROMISED) < 1e-15
ALT = ("Three circles. The unit circle about 0; a small circle of radius one half about -1/2 that touches it at -1; "
       "and a large circle of radius 3/2 about -1/2 that passes through the point 1, marked as the pole, and reaches "
       "out to -2 on the left.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cps-recentering", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def recentering(a):
    a.view(-2.3, 1.5, -1.75, 1.75)
    halo_axes(a, -2.2, 1.4, -1.7, 1.7, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, -1, 1],
           yticks=[-1, 1])
    a.circle((0, 0), R_OLD, color="series1", width=0.8)
    a.circle((B, 0), R_PROMISED, color="series2", width=0.8, dash="dashed")
    a.circle((B, 0), R_TRUE, color="series3", width=0.8)
    a.point((B, 0), label="b", pos="below")
    a.point((1, 0), hollow=True)
    a.label((-math.sqrt(0.5), -math.sqrt(0.5)), "|z| = 1", pos="below left", size="scriptsize", color="series1")
    a.label((B - 0.5, 1.3), r"|z - b| = 3/2", pos="above left", size="scriptsize", color="series3")
