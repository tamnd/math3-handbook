"""S24, Chapter 6, fig:pmc-circle-ellipse (01-pmc-motion.md).

(a) x = cos t, y = sin t: the unit circle, with the points for t = k pi/6. (b) x = 3 cos t, y = 2 sin t: the ellipse
x^2/9 + y^2/4 = 1. Each point of the ellipse lies straight below or above the point (3 cos t, 3 sin t) of the circle of
radius 3 (dashed), at 2/3 of its height.
"""
import math

from mhb.figlib import WIDE, figure

for k in range(12):
    t = k * math.pi / 6
    x, y = 3 * math.cos(t), 2 * math.sin(t)
    assert abs(x * x / 9 + y * y / 4 - 1) < 1e-12

ALT = ("Two panels. Panel a: the unit circle with twelve dots at the angles 0, 30, 60 and so on degrees, labelled "
       "t = 0, pi/2 and pi at three axis points, and an arrow showing the counterclockwise direction. "
       "Panel b: the ellipse with semi-axes 3 and 2 inside a dashed circle of radius 3. Twelve dots on the ellipse, "
       "each joined by a short dashed vertical segment to a dot on the circle at the same angle.")


@figure("s24-pmc-circle-ellipse", size=(WIDE, 2.2), panels=2, ratios=(1, 1.4), aspect="equal", alt=ALT)
def circ(a, b):
    a.axes(-1.6, 1.6, -1.5, 1.5, xticks=(), yticks=(), zero="", xlabel="", ylabel="")
    a.circle((0, 0), 1, color="accent", width=1.4)
    for k in range(12):
        t = k * math.pi / 6
        a.point((math.cos(t), math.sin(t)), color="ink", r=1.5)
    a.label((1, 0), "t = 0", pos="below right", size="footnotesize")
    a.label((0, 1), r"t = \tfrac{\pi}{2}", pos="above right", size="footnotesize")
    a.label((-1, 0), r"t = \pi", pos="below left", size="footnotesize")
    a.arrow((math.cos(0.5), math.sin(0.5)), (math.cos(0.62), math.sin(0.62)), color="accent", width=1.4)
    a.caption = r"$x = \cos t,\ y = \sin t$"
    b.axes(-3.5, 4.0, -3.3, 3.3, xticks=[-3, 3], xticklabels=["", ""], yticks=())
    b.label((-3, 0), "-3", pos="below left", size="footnotesize", gap=2.6)   # outside the curves
    b.label((3, 0), "3", pos="below right", size="footnotesize", gap=2.6)
    b.circle((0, 0), 3, color="muted", dash="dashed")
    b.curve([(3 * math.cos(i * math.pi / 80), 2 * math.sin(i * math.pi / 80)) for i in range(161)])
    for k in range(12):
        t = k * math.pi / 6
        p, q = (3 * math.cos(t), 2 * math.sin(t)), (3 * math.cos(t), 3 * math.sin(t))
        if abs(p[1] - q[1]) > 1e-9:
            b.segment(p, q, color="muted", dash="dashed")
        b.point(q, color="muted", r=1.3)
        b.point(p, color="ink", r=1.5)
    b.caption = r"$x = 3\cos t,\ y = 2\sin t$"
