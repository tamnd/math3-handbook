"""G13, Chapter 7, fig:prj-weighted. The curves v = cu of P(1, 1, 2) are the lines of the cone xz = y^2."""

from math import asin, cos, pi, sin

from mhb.figlib import FULL, figure

H, B = 2.9, 1.9
X0 = 6.6
STEPS = 6
RIM = asin(0.45 / H) * 180 / pi  # the outline of the cone touches the ellipse at this angle
# the curve v = cu consists of the points (1 : c : w) and the vertex; its image is (1 : c : c^2 : w)
for a in range(-3, 4):
    for w in range(-3, 4):
        x, y, z = 1, a, a * a
        assert x * z == y * y and (y, z) == (a * x, a * y)

ALT = ("Left, a triangle with a marked top corner u = v = 0 and lines from this corner to the bottom side w = 0. "
       "Right, a cone with a marked vertex at the top, lines from the vertex to the ellipse at the bottom, and the label xz = y squared.")


@figure("g13-prj-weighted", size=(FULL, 2.7), alt=ALT)
def weighted(c):
    for i in range(STEPS + 1):
        x = -B + 2 * B * i / STEPS
        edge = i in (0, STEPS)
        c.segment((0, H), (x, 0), color="ink" if edge else "accent", width=0.9)
    c.segment((-B, 0), (B, 0), color="ink", width=0.9)
    c.point((0, H), color="ink", r=2.5)
    c.label((0, H), "u = v = 0", pos="above", gap=6)
    c.label((-B / 2, H / 2), "v = 0", pos="left", gap=6)
    c.label((B / 2, H / 2), "u = 0", pos="right", gap=6)
    c.label((0, 0), "w = 0", pos="below", gap=6)
    c.arrow((3.0, 0.9), (4.2, 0.9), color="muted", width=0.8)
    c.label((3.6, 0.9), "\\cong", pos="above", gap=4)
    c.curve([(X0 + B * cos(t * pi / 60), 0.45 * sin(t * pi / 60)) for t in range(121)], color="ink", width=0.9)
    for deg in (RIM, 215, 250, 290, 325, 180 - RIM):
        p = (X0 + B * cos(deg * pi / 180), 0.45 * sin(deg * pi / 180))
        c.segment((X0, H), p, color="ink" if deg in (RIM, 180 - RIM) else "accent", width=0.9)
    c.point((X0, H), color="ink", r=2.5)
    c.label((X0, H), "(0 : 0 : 0 : 1)", pos="above", gap=6)
    c.label((X0, -0.45), "xz = y^2 , \\ w = 0", pos="below", gap=6)
