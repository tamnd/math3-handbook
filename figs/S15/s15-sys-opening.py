"""S15, Chapter 12, fig:sys-opening (index.md).

The path y = 2 + x - 0.1x^2 of a ball and the ramp y = 0.4x + 0.4 for x >= 0. They meet at (8, 3.6). Dashed
continuations to the left meet at (-2, -0.4), which is not on the ramp.
"""
from mhb.figlib import WIDE, figure

ball = lambda x: 2 + x - 0.1 * x * x
ramp = lambda x: 0.4 * x + 0.4
assert abs(ball(8) - 3.6) < 1e-12 and abs(ramp(8) - 3.6) < 1e-12
assert abs(ball(-2) - ramp(-2)) < 1e-12


@figure("s15-sys-opening", size=(WIDE, 2.4), aspect="auto", alt="A downward arc, the path of a ball, starts at height 2 above the origin, rises to 4.5 at x = 5 and comes down. A straight ramp rises from the point (0, 0.4) on the y-axis. The arc hits the ramp at (8, 3.6). Dashed continuations of both graphs to the left meet at a hollow point (-2, -0.4).")
def opening(c):
    c.axes(-3, 11, -1.5, 5.5, xticks=[2, 4, 6, 8, 10], yticks=[2, 4], grid=True)
    c.function(ball, -2.6, 0, color="ink", dash="dashed")
    c.function(ball, 0, 8, color="ink")
    c.function(ramp, -2.6, 0, color="accent", dash="dashed")
    c.function(ramp, 0, 10.5, color="accent")
    c.point((0, 2), color="ink")
    c.point((8, 3.6), "(8, 3.6)", pos="below right", color="accent")
    c.point((-2, -0.4), "(-2, -0.4)", pos="below right", color="muted", hollow=True)
    c.label((5, ball(5)), "y = 2 + x - 0.1x^2", pos="above", size="footnotesize")
    c.label((3, ramp(3)), "y = 0.4x + 0.4", pos="below right", size="footnotesize", color="accent")
