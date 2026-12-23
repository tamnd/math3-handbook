"""G13, Chapter 11, fig:flm-open. The image of a disc under xy, and the image of a square under (x, u) -> (x, xu)."""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

R = 1.1
TOP = R * R / 2                                       # |xy| < r^2/2 on the open disc with the radius r
SAMPLES = [(R * i / 20 * cos(pi * j / 40), R * i / 20 * sin(pi * j / 40)) for i in range(20) for j in range(80)]
assert all(abs(x * y) < TOP for x, y in SAMPLES)
assert abs(R * cos(pi / 4) * R * sin(pi / 4) - TOP) < 1e-12
for i in range(-9, 10):
    for j in range(-9, 10):
        x, y = i / 10, i / 10 * j / 10
        assert (x, y) == (0, 0) or abs(y) < abs(x) < 1
ALT = ("Left, an open disc with some hyperbolas in it, and an arrow to an open interval on a vertical line. Right, an open square, and "
       "an arrow to a figure of two open triangles that touch in one point, the origin.")


@figure("g13-flm-open", size=(FULL, 1.9), alt=ALT)
def open_map(c):
    c.region([(R * cos(2 * pi * i / 120), R * sin(2 * pi * i / 120)) for i in range(120)], color="accent", k=0.86)
    c.circle((0, 0), R, color="accent", width=0.9, dash="dashed")
    for t in (0.15, 0.38):
        for s in (1, -1):
            pts = [(x / 200, t * s / (x / 200)) for x in range(1, 240)]
            pts = [p for p in pts if p[0] ** 2 + p[1] ** 2 < R * R]
            c.path(pts, color="ink", width=0.8)
            c.path([(-x, -y) for x, y in pts], color="ink", width=0.8)
    c.segment((-R, 0), (R, 0), color="ink", width=0.8)
    c.segment((0, -R), (0, R), color="ink", width=0.8)
    c.arrow((1.35, 0), (2.25, 0), color="muted", width=0.9)
    c.label((1.8, 0), "xy", pos="above", gap=4, size="footnotesize")
    c.segment((2.7, -1.2), (2.7, 1.2), color="muted", width=0.6)
    c.segment((2.7, -TOP), (2.7, TOP), color="accent", width=2.4)
    for t in (TOP, -TOP):
        c.point((2.7, t), color="accent", hollow=True, r=2.2)
    c.label((2.7, 1.2), "t", pos="right", gap=4, size="footnotesize")
    c.label((2.7, TOP), "r^2/2", pos="right", gap=6, size="footnotesize")
    c.label((2.7, -TOP), "-r^2/2", pos="right", gap=6, size="footnotesize")
    o = 5.4
    c.region([(o - 1, -1), (o + 1, -1), (o + 1, 1), (o - 1, 1)], color="accent", k=0.86)
    c.polygon([(o - 1, -1), (o + 1, -1), (o + 1, 1), (o - 1, 1)], color="accent", width=0.9, dash="dashed")
    c.segment((o, -1), (o, 1), color="ink", width=1.2)
    c.label((o, 1), "x = 0", pos="above", gap=4, size="footnotesize")
    c.arrow((o + 1.25, 0), (o + 2.15, 0), color="muted", width=0.9)
    c.label((o + 1.7, 0), "(x, xu)", pos="above", gap=4, size="footnotesize")
    q = o + 3.4
    for s in (1, -1):
        tri = [(q, 0), (q + s, s), (q + s, -s)]
        c.region(tri, color="accent", k=0.86)
        c.polygon(tri, color="accent", width=0.9, dash="dashed")
    c.point((q, 0), color="ink", r=2.2)
    c.label((q, -0.1), "0", pos="below", gap=5, size="footnotesize")
