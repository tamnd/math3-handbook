"""N11, Chapter 3, fig:ewk-interface. Lines of the heat flux near a disc with another conductivity.

The conductivity is k in the unit disc and 1 outside, and far away the flux is (1, 0). With b = (1 - k)/(1 + k) and
c = 2/(1 + k) the stream function is (r - b/r) sin(theta) outside and k c r sin(theta) inside. Its level lines are
the lines of the flux. The program checks that the stream function is continuous and that the angles with the normal
satisfy tan(theta_1)/tan(theta_2) = k_1/k_2 at the circle.
"""

import math

from mhb.figlib import FULL, figure

X, Y = 2.3, 1.6
LEVELS = [0.3 * i for i in range(-6, 7)]


def height(k, s, x):
    """The y with stream function s at the abscissa x."""
    b, inner = (1 - k) / (1 + k), 2 * k / (1 + k)
    y = s / inner
    if x * x + y * y <= 1:
        return y
    if s == 0:
        return 0.0
    lo, hi = math.sqrt(max(0, 1 - x * x)), 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * (1 - b / (x * x + m * m)) < abs(s) else (lo, m)
    return math.copysign(lo, s)


for k in (4, 0.25):
    b, inner = (1 - k) / (1 + k), 2 * k / (1 + k)
    assert abs((1 - b) - inner) < 1e-12
    for th in (2.2, 2.6, 3.0):
        n, t = (math.cos(th), math.sin(th)), (-math.sin(th), math.cos(th))
        # the flux outside is the gradient of (r + b/r) cos(theta), at r = 1
        out = ((1 - b) * math.cos(th), -(1 + b) * math.sin(th))
        ins = (inner * n[0], inner * t[0])
        assert abs(out[0] - ins[0]) < 1e-12
        assert abs((ins[1] / ins[0]) / (out[1] / out[0]) - k) < 1e-9

ALT = ("Two panels with a shaded disc in a field of lines that run from left to right. (a) The lines bend toward the"
       " disc and run through it as close horizontal lines. (b) The lines bend away from the disc, and only three "
       "horizontal lines cross it. At the circle the lines have corners.")


@figure("n11-ewk-interface", size=(FULL * 0.85, 1.7), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c, k, name in ((one, 4, "k = 4"), (two, 0.25, r"k = \tfrac14")):
        c.view(-X, X, -Y, Y)
        c.circle((0, 0), 1, fill="light!60", color="muted", width=0.7, layer=1)
        for s in LEVELS:
            pts = [(-X + 2 * X * i / 460, height(k, s, -X + 2 * X * i / 460)) for i in range(461)]
            c.path(pts, color="accent", width=0.9)
            if abs(pts[45][1]) < Y - 0.05:
                c.path(pts[25:46], color="accent", width=0.9, arrow="->")
        c.label((0, 0), name, pos="center", size="footnotesize", halo=True)
