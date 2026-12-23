"""G13, Chapter 8, fig:qcoh-direct-image. A sheaf of rank 1 on a double cover of a line, and its direct image of rank 2.

The cover is s -> s^2. A point s of the curve is drawn at (s^2, s). The branch point is s = 0.
"""

import math

from mhb.figlib import FULL, figure, tint

Y0, SCALE = 2.6, 0.85          # the point y of the base and the height of the curve
S = math.sqrt(Y0)
assert abs(S ** 2 - (-S) ** 2) < 1e-12
BASE, SHIFT = -2.5, 5.6
U1, U2 = (0.34, 0.2), (0.42, -0.1)           # the directions of the two fibres


def curve(s):
    return s * s, SCALE * s


ALT = ("Left, a curve X in the form of a parabola that opens to the right, over a line Y. Two points x_1 and x_2 of the curve with "
       "short segments lie over the point y, and the vertex lies over the point b. An arrow f goes down from X to Y. Right, the line "
       "Y again, with a small plane spanned by two lines over y, and a small plane over b.")


@figure("g13-qcoh-direct-image", size=(FULL, 2.3), alt=ALT)
def direct_image(c):
    c.curve([curve(-2 + 4 * k / 80) for k in range(81)], color="ink", width=1.2)
    c.label(curve(2), "X", pos="right", gap=5)
    for s, u, name in ((S, U1, "x_1"), (-S, U2, "x_2")):
        x, y = curve(s)
        c.segment((x - 1.2 * u[0], y - 1.2 * u[1] - 0.0), (x + 1.2 * u[0], y + 1.2 * u[1]), color="accent", width=2.2)
        c.point((x, y), color="ink", r=2.0)
        c.label((x if s > 0 else x - 0.35, y), name, pos="above" if s > 0 else "below", gap=8, size="footnotesize")
    c.segment((0, -0.42), (0, 0.42), color="accent", width=2.2)
    c.point(curve(0), color="ink", r=2.0)
    for x, name in ((0, "b"), (Y0, "y")):
        c.segment((x, BASE), curve(0 if x == 0 else -S), color="muted", width=0.5, dash="dashed", layer=0)
        c.point((x, BASE), color="ink", r=2.0)
        c.label((x, BASE), name, pos="below", gap=5, size="footnotesize")
    c.segment(curve(-S), curve(S), color="muted", width=0.5, dash="dashed", layer=0)
    c.segment((-0.6, BASE), (4.1, BASE), color="ink", width=1.0, layer=0)
    c.label((4.1, BASE), "Y", pos="right", gap=5)
    c.arrow((1.3, -1.25), (1.3, BASE + 0.25), width=0.8)
    c.label((1.3, (BASE - 1.0) / 2), "f", pos="left", gap=5, size="footnotesize")
    # the direct image
    mid = -0.75
    c.segment((SHIFT - 0.6, BASE), (SHIFT + 4.1, BASE), color="ink", width=1.0, layer=0)
    c.label((SHIFT + 4.1, BASE), "Y", pos="right", gap=5)
    for x, name in ((0, "b"), (Y0, "y")):
        o = (SHIFT + x, mid)
        a, b = (0.58, 0.36), (0.58, -0.36)
        c.segment((o[0], BASE), (o[0], mid - 0.74), color="muted", width=0.5, dash="dashed", layer=0)
        c.path([(o[0] - a[0] - b[0], o[1] - a[1] - b[1]), (o[0] + a[0] - b[0], o[1] + a[1] - b[1]),
                (o[0] + a[0] + b[0], o[1] + a[1] + b[1]), (o[0] - a[0] + b[0], o[1] - a[1] + b[1])], color="accent", width=0.8,
               closed=True, fill=tint("accent", 0.8), layer=0)
        if x:
            for v in (a, b):
                c.segment((o[0] - 0.8 * v[0], o[1] - 0.8 * v[1]), (o[0] + 0.8 * v[0], o[1] + 0.8 * v[1]), color="accent", width=2.2)
        c.point(o, color="ink", r=2.0)
        c.point((SHIFT + x, BASE), color="ink", r=2.0)
        c.label((SHIFT + x, BASE), name, pos="below", gap=5, size="footnotesize")
    c.label((1.75, 2.35), r"\mathcal{F}", pos="center")
    c.label((SHIFT + 1.75, 2.35), r"f_\ast\mathcal{F}", pos="center")
