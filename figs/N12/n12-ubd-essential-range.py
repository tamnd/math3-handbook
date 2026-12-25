"""N12, Chapter 1, fig:ubd-essential-range. The function g(x) = x^2 on [0, 1], changed to 3/2 at the points 1/k.

The changed values sit on a set of measure zero, so the essential range of g is the range of x^2, the interval
[0, 1], and 3/2 is not in it. The program checks this from the definition on a grid: for each value y of a grid on
[0, 2] and r = 0.05 it measures the set {x : |x^2 - y| < r} (the points 1/k add nothing), and the set has positive
measure exactly when y lies within r of [0, 1].
"""

from mhb.figlib import figure

KS = range(1, 21)
CHANGED = [1 / k for k in KS]


def measure_near(y, r):
    """The measure of {x in [0, 1] : |x^2 - y| < r}: the x with y - r < x^2 < y + r."""
    lo = max(0.0, y - r) ** 0.5 if y - r > 0 else 0.0
    hi = min(1.0, max(0.0, y + r) ** 0.5)
    return max(0.0, hi - lo)


r = 0.05
for i in range(201):
    y = 2 * i / 200
    near = -r < y < 1 + r
    assert (measure_near(y, r) > 0) == near, y
assert measure_near(1.5, r) == 0   # the value 3/2 is taken only at the points 1/k

ALT = ("Axes from 0 to 1 across and 0 to 1.6 up. The parabola y = x^2 from (0, 0) to (1, 1), and hollow dots at "
       "height 3/2 above the points x = 1, 1/2, 1/3, ..., crowding toward 0. On the vertical axis a thick bar covers "
       "[0, 1], labeled ess ran g; the value 3/2 has a tick but no bar.")


@figure("n12-ubd-essential-range", size=(3.4, 2.4), aspect="auto", alt=ALT)
def essential_range(c):
    c.axes(0, 1.08, 0, 1.6, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.5],
           yticklabels=["0.5", "1", r"\frac32"], over=0.06)
    c.function(lambda x: x * x, 0, 1, n=200, color="accent", width=1.0)
    for x in CHANGED:
        c.point((x, 1.5), color="ink", hollow=True, r=1.3)
    c.segment((0, 0), (0, 1), color="accent", width=2.6)
    c.label((0.55, 1.0), r"\operatorname{ess\,ran} g = [0, 1]", pos="above left", size="scriptsize",
            color="accent", gap=4)
