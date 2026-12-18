"""G4, Chapter 4, fig:pou-transverse.

Three panels with the x-axis Z and the parabola M_c: y = x^2 - c in the plane. (a) c = 0.6: the curves cross at
(+-sqrt(c), 0), where the tangent line of M_c has the slope +-2 sqrt(c); the tangent lines of M_c there are drawn
dashed. (b) c = 0: the curves touch at the origin, where the tangent line of M_c is the x-axis itself. (c) c = -0.4:
the curves are disjoint.

The program finds the meeting points as the roots of x^2 - c on a fine grid, and checks that their number is 2, 1
and 0, and that the slope 2x of M_c is not 0 at the two points of panel (a) but is 0 at the point of panel (b), so
that the tangent lines span the plane in (a) and do not in (b).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CS = (0.6, 0.0, -0.4)
X0, X1 = -1.45, 1.45


def meets(c):
    """The x with x^2 = c, found as sign changes of x^2 - c on a grid or as touching zeros."""
    xs = np.linspace(X0, X1, 2901)
    ys = xs ** 2 - c
    out = [0.5 * (xs[i] + xs[i + 1]) for i in range(len(xs) - 1) if ys[i] * ys[i + 1] < 0]
    out += [x for x, y in zip(xs, ys) if abs(y) < 1e-12]
    return out


MEETS = [meets(c) for c in CS]
assert [len(m) for m in MEETS] == [2, 1, 0]
assert all(abs(2 * x) > 1.5 for x in MEETS[0]) and abs(2 * MEETS[1][0]) < 1e-9

ALT = ("Three panels, each with the horizontal x-axis labelled Z and an upward parabola labelled M_c. On the left "
       "the parabola dips below the axis and crosses it at two points, where its dashed tangent lines cross the "
       "axis at an angle. In the middle the parabola touches the axis at the origin, where both share the "
       "horizontal tangent line. On the right the parabola lies wholly above the axis.")


@figure("g4-pou-transverse", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def transverse(*panels):
    xs = np.linspace(X0, X1, 241)
    for k, (p, c, m) in enumerate(zip(panels, CS, MEETS)):
        p.segment((X0 - 0.1, 0), (X1 + 0.1, 0), color="ink", width=0.9)
        p.label((X1 + 0.1, 0), "Z", pos="below left")
        ys = xs ** 2 - c
        keep = ys <= 1.45
        p.curve(list(zip(xs[keep], ys[keep])), color="series1", width=1.4)
        p.label((math.sqrt(1.45 + c), 1.45), "M_c", pos="right", color="series1")
        for x in m:
            s = 2 * x
            d = 0.95 / math.hypot(1, s)
            p.segment((x - d, -s * d), (x + d, s * d), color="series2", width=1.1, dash="dashed")
            p.point((x, 0), color="series2", r=2.0)
        p.text((0, -1.1), f"$c = {c:g}$", pos="center")
        p.view(-1.75, 1.75, -1.3, 1.7)
