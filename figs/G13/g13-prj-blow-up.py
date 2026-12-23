"""G13, Chapter 7, fig:prj-blow-up. The blow-up of the plane in (x^2, y): the plane and the two pieces."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

CS = [1.0, 0.45, -0.7]
R, G1, G2 = 1.6, 5.2, 10.4
H, TILT, TURN = 1.45, 0.22, 25 * pi / 180


def cone(x, y, u):
    """The picture of a point of the cone uy = x^2; the vertical coordinate is (u + y)/2, and it is a right circular cone."""
    a, b = (u + y) / 2, (u - y) / 2
    assert abs(a * a - b * b - x * x) < 1e-9
    return 0.95 * (b * cos(TURN) + x * sin(TURN)), a + TILT * (x * cos(TURN) - b * sin(TURN))


def rim(t, h):
    """The point of the cone at the height h and the angle t."""
    return cone(h * sin(t), h * (1 - cos(t)), h * (1 + cos(t)))


SLOPE = -1.0
line = lambda x: cone(x, SLOPE * x, x / SLOPE)

ALT = ("Left, the plane with three parabolas that touch the x axis at the origin and a dashed line through the origin. Middle, a plane "
       "with a thick vertical line E and three horizontal lines s = c. Right, a double cone with a thick line E and a dashed line, "
       "both through its vertex.")


@figure("g13-prj-blow-up", size=(FULL, 2.3), alt=ALT)
def blow_up(c):
    c.segment((-R, 0), (R, 0), color="muted", width=0.7)
    c.label((R, 0), "x", pos="right", gap=4)
    for a in CS:
        m = min(R, (R / abs(a)) ** 0.5)
        c.curve([(m * i / 30, a * (m * i / 30) ** 2) for i in range(-30, 31)], color="accent", width=1.0)
    c.segment((-R, 0.62 * R), (R, -0.62 * R), color="ink", width=0.9, dash="dashed")
    c.point((0, 0), color="ink", r=2.4)
    c.label((0, -R), "\\mathbb{A}^2", pos="below", gap=6)
    c.segment((G1, -R), (G1, R), color="ink", width=2.4)
    c.label((G1, R), "E", pos="above", gap=5)
    for a in CS:
        c.segment((G1 - R, 1.3 * a), (G1 + R, 1.3 * a), color="accent", width=1.0)
        c.point((G1, 1.3 * a), color="accent", r=2.2)
    c.label((G1 + R, 1.3 * CS[0]), "s = c", pos="right", gap=5, color="accent")
    c.label((G1, -R), "\\operatorname{Spec} k[x, s]", pos="below", gap=6)
    move = lambda p: (G2 + p[0], p[1])
    for h in (H, -H):
        ring = [move(rim(2 * pi * i / 120, h)) for i in range(121)]
        c.curve(ring, color="muted", width=0.8)
        slope = lambda q: (q[0] - G2) / abs(q[1])  # the outline of the cone touches the ellipse where this is extreme
        for q in (min(ring, key=slope), max(ring, key=slope)):
            c.segment((G2, 0), q, color="muted", width=0.8)
    c.segment(move(cone(0, 0, -2 * H)), move(cone(0, 0, 2 * H)), color="ink", width=2.4)
    c.segment(move(line(-H)), move(line(H)), color="ink", width=0.9, dash="dashed")
    c.point((G2, 0), color="ink", r=2.4)
    c.label((G2 + 1.4, 1.2), "E", pos="right", gap=5)
    c.label((G2, -R), "uy = x^2", pos="below", gap=6)
