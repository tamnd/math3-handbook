"""G13, Chapter 9, fig:lbd-cone. The cone uv = w^2 and its tangent plane u = 0 along the line L."""

from math import cos, pi, sin

from mhb.figlib import figure, tint

H, TILT, TURN = 1.45, 0.24, -38 * pi / 180


def view(u, v, w):
    """The picture of a point; in the coordinates (u - v)/2, w and the height (u + v)/2 the cone is a right circular cone."""
    h, b = (u + v) / 2, (u - v) / 2
    return b * cos(TURN) + w * sin(TURN), h + TILT * (w * cos(TURN) - b * sin(TURN))


def ring(t, h):
    """The point of the cone at the height h and the angle t."""
    u, v, w = h * (1 + cos(t)), h * (1 - cos(t)), h * sin(t)
    assert abs(u * v - w * w) < 1e-9
    return view(u, v, w)


# on the plane u = 0 the equation of the cone is w^2 = 0, the line L counted twice
assert all((0 * v - w * w == 0) == (w == 0) for v in range(-3, 4) for w in range(-3, 4))
V, S = 2 * H + 1.0, 1.25

ALT = ("A double cone with its vertex in the middle, and a shaded parallelogram, a piece of the plane u = 0. The plane touches the cone "
       "along the thick line L, which goes through the vertex.")


@figure("g13-lbd-cone", size=(4.6, 2.7), alt=ALT)
def cone(c):
    c.polygon([view(0, -V, -S), view(0, V, -S), view(0, V, S), view(0, -V, S)], color="muted", width=0.6, fill=tint("accent", 0.85))
    for h in (H, -H):
        pts = [ring(2 * pi * i / 180, h) for i in range(181)]
        c.curve(pts, color="ink", width=0.8)
        slope = lambda q: q[0] / abs(q[1])
        for q in (min(pts, key=slope), max(pts, key=slope)):
            c.segment((0, 0), q, color="ink", width=0.8)
        for i in range(0, 180, 15):
            c.segment((0, 0), pts[i], color="light", width=0.4)
    c.segment(view(0, -V, 0), view(0, V, 0), color="accent", width=2.0)
    c.point((0, 0), color="ink", r=2.6)
    c.label(view(0, -V, 0), "L", pos="below", gap=5, color="accent")
    c.label(view(0, -V, -S), "u = 0", pos="right", gap=6)
    c.label(ring(0, -H), "uv = w^2", pos="left", gap=16)
