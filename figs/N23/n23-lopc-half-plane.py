"""N23, Chapter 10, fig:lopc-half-plane. The half-planes of convergence and of absolute convergence, and a sector."""

import math

from mhb.figlib import FULL, figure

X0, X1, Y = -1.2, 3.6, 1.55
S0 = (0.45, -0.35)
DELTA = math.radians(28)


def side(sign):
    """The end of the side of the sector on the border of the picture."""
    r = (Y - sign * S0[1]) / math.cos(DELTA)
    return S0[0] + r * math.sin(DELTA), S0[1] + sign * r * math.cos(DELTA)


assert side(1)[0] < X1 and side(-1)[0] < X1 and abs(side(1)[1] - Y) < 1e-12 and abs(side(-1)[1] + Y) < 1e-12

ALT = ("The plane of s. The half-plane to the right of the imaginary axis is lightly shaded, and the part to the right of the "
       "vertical line at 1 is darker. A point s0 lies between the two lines. Two rays go from it up and down to the right and "
       "bound a sector that contains the horizontal direction. The angle between the upper ray and the dashed vertical line "
       "through s0 is marked delta.")


@figure("n23-lopc-half-plane", size=(FULL * 0.75, 3.0), alt=ALT)
def half_plane(c):
    c.view(X0, X1, -Y, Y)
    c.path([(0, -Y), (1, -Y), (1, Y), (0, Y)], color=None, closed=True, fill="series1!10", layer=1)
    c.path([(1, -Y), (X1, -Y), (X1, Y), (1, Y)], color=None, closed=True, fill="series1!25", layer=1)
    c.segment((X0, 0), (X1, 0), color="muted", width=0.5)
    c.segment((0, -Y), (0, Y), color="series1", width=1.2)
    c.segment((1, -Y), (1, Y), color="series1", width=1.2)
    c.segment((S0[0], S0[1]), (S0[0], Y), color="ink", width=0.6, dash="dashed")
    for sign in (1, -1):
        c.segment(S0, side(sign), color="series2", width=1.3)
    arc = [(S0[0] + 0.75 * math.sin(DELTA * j / 20), S0[1] + 0.75 * math.cos(DELTA * j / 20)) for j in range(21)]
    c.path(arc, color="ink", width=0.7)
    mid = DELTA / 2
    c.label((S0[0] + 0.93 * math.sin(mid), S0[1] + 0.93 * math.cos(mid)), r"\delta", pos="center", size="footnotesize")
    c.point(S0, color="series2", r=2.2)
    c.label(S0, "s_0", pos="below left", size="footnotesize", color="series2", gap=2)
    c.label((0, 0), r"\sigma_c = 0", pos="below left", size="footnotesize", gap=4)
    c.label((1, 0), r"\sigma_a = 1", pos="below right", size="footnotesize", gap=4)
    c.label((2.3, 0.75), r"S_\delta", pos="center", size="small", color="series2")
    c.label((X0 + 0.2, Y - 0.2), "s", pos="center", size="small")
