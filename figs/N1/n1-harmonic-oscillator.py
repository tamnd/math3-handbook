"""N1, Chapter 17, fig:ode-harmonic-oscillator. Solutions of y'' + y = 0 in the (y, y') plane.

The solution with y(0) = a, y'(0) = b is y = a cos x + b sin x, and the point (y(x), y'(x)) stays on the circle
of radius sqrt(a^2 + b^2), because y^2 + y'^2 is constant (thm:sin-cos-ode). The figure draws the circles of
radius 0.5, 1 and 1.5, arrows for the clockwise sense, and the points (cos x, -sin x) for x = k pi/4,
k = 0, ..., 7. The method: the program checks y^2 + y'^2 = a^2 + b^2 along sampled solutions, checks the sense
(at x = 0 on the circle of radius 1 the point moves down, as y'' = -y = -1 < 0), and checks that one turn takes 2 pi.
"""

import math

from mhb.figlib import HALF, figure, style

for a, b in ((1, 0), (0.3, 0.4), (-1.2, 0.9)):
    for k in range(100):
        x = k / 10
        y, yp = a * math.cos(x) + b * math.sin(x), -a * math.sin(x) + b * math.cos(x)
        assert abs(y * y + yp * yp - (a * a + b * b)) < 1e-12
        ypp = -a * math.cos(x) - b * math.sin(x)
        assert abs(ypp + y) < 1e-12
assert -math.sin(0.01) < 0
assert abs(math.cos(2 * math.pi) - 1) < 1e-15 and abs(math.sin(2 * math.pi)) < 1e-15

PTS = [(math.cos(k * math.pi / 4), -math.sin(k * math.pi / 4)) for k in range(8)]

ALT = ("Three circles about the origin, of radius 0.5, 1 and 1.5, in a plane with the axes y and y'. Arrows on "
       "the circles point clockwise. Eight points sit on the unit circle at equal steps, starting at (1, 0) and "
       "then going down: the solution cos x at x = 0, pi/4, ..., 7 pi/4.")


@figure("n1-harmonic-oscillator", size=(HALF + 0.6, 2.2), alt=ALT)
def harmonic_oscillator(c):
    c.axes(-1.7, 1.7, -1.7, 1.7, xlabel="y", ylabel="y'", xticks=[-1.5, 0.5, 1.5], yticks=[-1.5, 0.5, 1.5],
           xticklabels=["", "", ""], yticklabels=["", "", ""], over=0.55)
    for t in (-1.5, 0.5, 1.5):
        c.label((t, 0), f"{t:g}", pos="below left" if t < 0 else "below right", size="footnotesize", gap=2.6)
        c.label((0, t), f"{t:g}", pos="below left" if t < 0 else "above left", size="footnotesize", gap=2.6)
    for r in (0.5, 1, 1.5):
        col = "accent" if r == 1 else "ink"
        w = style.CURVE if r == 1 else style.VECTOR
        c.circle((0, 0), r, color=col, width=w)
        t0, t1 = math.radians(135), math.radians(120)
        c.arrow((r * math.cos(t0), r * math.sin(t0)), (r * math.cos(t1), r * math.sin(t1)), color=col, width=w)
    for k, p in enumerate(PTS):
        c.point(p, r=1.8, color="accent")
    c.label((0.736, 0.11), "x = 0", pos="center", size="scriptsize")
    c.label((-0.02, -1), r"x = \pi/2", pos="below right", size="scriptsize", gap=1)
