"""S24, Chapter 7, fig:plr-sectors (04-plr-roses.md).

The petal of r = cos 2 theta for -pi/4 <= theta <= pi/4, covered by 12 sectors of the angle pi/24. The sector from
theta_i to theta_i + pi/24 has the radius |cos 2 theta_i|, the radius of the curve at its first edge, theta_i =
-pi/4 + i pi/24.
"""
import math

from mhb.figlib import figure

DT = math.pi / 24
TH = [-math.pi / 4 + i * DT for i in range(12)]
area = sum(0.5 * math.cos(2 * t) ** 2 * DT for t in TH)
assert abs(area - math.pi / 8) < 1e-12

ALT = ("A single petal along the positive x-axis, from the pole out to the point (1, 0), covered by twelve thin "
       "shaded sectors with their tips at the pole. The sectors follow the outline of the petal closely, some a "
       "little inside it and some a little outside.")


@figure("s24-plr-sectors", size=(2.8, 2.0), aspect="equal", alt=ALT)
def sectors(c):
    for t in TH:
        r = abs(math.cos(2 * t))
        arc = [(r * math.cos(t + DT * j / 10), r * math.sin(t + DT * j / 10)) for j in range(11)]
        c.region([(0, 0)] + arc, color="accent", k=0.75, edge="muted", width=0.3)
    n = 200
    pts = []
    for i in range(n + 1):
        t = -math.pi / 4 + math.pi / 2 * i / n
        r = math.cos(2 * t)
        pts.append((r * math.cos(t), r * math.sin(t)))
    c.curve(pts)
    c.segment((-0.15, 0), (1.25, 0), color="ink", width=0.5)
    c.point((0, 0), "O", pos="above left")   # off the axis line
    c.point((1, 0), "(1, 0)", pos="above right", size="footnotesize")
