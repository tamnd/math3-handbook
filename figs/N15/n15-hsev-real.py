"""N15, Chapter 1, fig:hsev-real. The level lines of xy/(x^2 + y^2).

The value on the half line with the angle a is sin(2a)/2. The program checks this on several radii.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def g(x, y):
    return x * y / (x * x + y * y)


VALUES = {15: r"\frac14", 45: r"\frac12", 75: r"\frac14", 105: r"-\frac14", 135: r"-\frac12", 165: r"-\frac14"}
for deg, num in {15: 0.25, 45: 0.5, 75: 0.25, 105: -0.25, 135: -0.5, 165: -0.25}.items():
    a = np.radians(deg)
    r = np.array([0.001, 0.1, 1.0, 2.0])
    assert np.allclose(g(r * np.cos(a), r * np.sin(a)), num)
    assert np.allclose(g(-r * np.cos(a), -r * np.sin(a)), num)
assert g(0.0, 1.0) == 0 and g(1.0, 0.0) == 0

ALT = ("The plane with the axes x and y. Twelve half lines start at the origin, and at the end of each one is the value "
       "of the function on it: one half at 45 degrees and at 225 degrees, minus one half at 135 and 315 degrees, one "
       "quarter and minus one quarter on the half lines close to the axes. On the axes the value is 0. The origin is a "
       "hollow dot.")


@figure("n15-hsev-real", size=(WIDE, 3.0), alt=ALT)
def real(c):
    c.view(-2.75, 2.95, -2.6, 2.75)
    c.axes(-2.2, 2.2, -2.2, 2.2, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="")
    for deg, tex in VALUES.items():
        for turn in (0, 180):
            a = np.radians(deg + turn)
            u = np.array([np.cos(a), np.sin(a)])
            color = "series1" if deg < 90 else "series2"
            c.segment(0.08 * u, 2.05 * u, color=color, width=1.4 if deg % 90 == 45 else 0.9,
                      dash="solid" if deg < 90 else "dashed")
            c.label(2.32 * u, tex, pos="center", color=color, size="footnotesize")
    c.point((0, 0), hollow=True, r=2.2)
