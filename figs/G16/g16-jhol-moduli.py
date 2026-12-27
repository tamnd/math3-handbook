"""G16, Chapter 9, fig:jhol-moduli. The spheres through a point for a path of structures, as a curve over t.

The curve is t = (1 + q(y))/2 with a cubic polynomial q, for y from -1 to 1. The program asserts that it is over the
interval from 0 to 1, that the number of points over each general t is odd, and that it is 1, 3 and 1 at the three
marked values.
"""

import numpy as np

from mhb.figlib import figure

over = lambda y: (1 + 2.6 * y**3 - 1.6 * y) / 2


def points(t):
    r = np.roots([1.3, 0, -0.8, 0.5 - t])
    return sorted(float(z.real) for z in r if abs(z.imag) < 1e-9 and abs(z.real) < 1 + 1e-9)


y = np.linspace(-1, 1, 201)
assert np.isclose(over(-1), 0) and np.isclose(over(1), 1) and over(y).min() > -1e-12 and over(y).max() < 1 + 1e-12
folds = sorted(over(s * np.sqrt(1.6 / 7.8)) for s in (1, -1))
assert all(len(points(t)) == (3 if folds[0] < t < folds[1] else 1) for t in np.linspace(0.005, 0.995, 100))
MARKED = (0.12, 0.5, 0.88)
assert [len(points(t)) for t in MARKED] == [1, 3, 1]

ALT = ("A blue curve over a horizontal axis from 0 to 1. It rises from the lower left, turns back to the left, turns "
       "again, and ends at the upper right. Three dashed vertical lines meet it in one, three and one points, marked "
       "by orange dots. The numbers 1, 3, 1 are above the lines.")


@figure("g16-jhol-moduli", size=(4.0, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 1, 0, 2, xlabel="t", ylabel="", xticks=(0, 1), yticks=(), zero="", over=0.07)
    c.path(np.stack([over(y), 1.05 + 0.85 * y], axis=-1), color="series1", width=1.4)
    for t in MARKED:
        c.path([(t, 0), (t, 2.05)], color="muted", width=0.6, dash="dashed")
        for p in points(t):
            c.point((t, 1.05 + 0.85 * p), color="series2", r=2.4)
        c.label((t, 2.05), str(len(points(t))), pos="above")
    c.view(-0.04, 1.12, -0.25, 2.4)
