"""G13, Chapter 7, fig:prj-homogeneous. The cone over a conic: its lines are the points of Proj, its vertex is left out."""

from math import cos, pi, sin, sqrt

from mhb.figlib import FULL, figure

H, RX, RY = 2.0, 1.7, 0.42
# three points of the conic xz = y^2, and the angles where the picture shows them
POINTS = [((1, 0, 0), 222), ((1, 1, 1), 270), ((0, 0, 1), 318)]
assert all(x * z == y * y for (x, y, z), _ in POINTS)
rim = lambda deg: (RX * cos(deg * pi / 180), H + RY * sin(deg * pi / 180))
X0 = 6.6
# the outline of the cone touches the ellipse at this height and half width
EDGE = (RX * sqrt(1 - (RY / H) ** 2), H - RY * RY / H)

ALT = ("Left, a double cone with three lines through its vertex. The vertex has a hollow point and the label S plus. "
       "Right, an ellipse with three points (1 : 0 : 0), (1 : 1 : 1) and (0 : 0 : 1). An arrow goes from the cone to the ellipse.")


@figure("g13-prj-homogeneous", size=(FULL, 2.7), alt=ALT)
def homogeneous(c):
    for s in (1, -1):
        c.curve([(RX * cos(t * pi / 60), s * H + RY * sin(t * pi / 60)) for t in range(121)], color="muted", width=0.8)
        for side in (-1, 1):
            c.segment((0, 0), (side * EDGE[0], s * EDGE[1]), color="muted", width=0.8)
    for _, deg in POINTS:
        x, y = rim(deg)
        c.segment((-x, -y), (x, y), color="accent", width=1.0)
    c.point((0, 0), color="ink", hollow=True, r=2.6)
    c.label((0, 0), "S_+", pos="right", gap=12)
    c.label((-RX, 0), "\\operatorname{Spec} S_\\bullet", pos="left", gap=2)
    c.arrow((2.6, 0), (4.0, 0), color="muted", width=0.8)
    c.curve([(X0 + RX * cos(t * pi / 60), 1.05 * sin(t * pi / 60)) for t in range(121)], color="muted", width=0.9)
    for (p, deg), pos in zip(POINTS, ("left", "below", "right")):
        q = (X0 + RX * cos(deg * pi / 180), 1.05 * sin(deg * pi / 180))
        c.point(q, color="accent", r=2.5)
        c.label(q, "(%d : %d : %d)" % p, pos="below", gap=6, size="footnotesize") if pos == "below" else c.label(
            q, "(%d : %d : %d)" % p, pos=pos, gap=6, size="footnotesize")
    c.label((X0, 1.05), "\\operatorname{Proj} S_\\bullet", pos="above", gap=6)
