"""G7, Chapter 3, fig:mrat-opening. Lines through P = (-1, 0) that cross the circle and the wall x = 0.

The line of slope t meets the wall at (0, t) and the circle at ((1 - t^2)/(1 + t^2), 2t/(1 + t^2)). The program checks with
exact fractions that these points lie on the circle and on the line, and that t = 1/2 gives (3/5, 4/5).
"""

from fractions import Fraction as F

from mhb.figlib import figure, style

SLOPES = [F(-6, 5), F(-2, 5), F(1, 8), F(1, 2), F(6, 5)]
Q = {t: ((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in SLOPES}
for t, (x, y) in Q.items():
    assert x * x + y * y == 1 and y == t * (x + 1)
assert Q[F(1, 2)] == (F(3, 5), F(4, 5))

ALT = ("A circle with its centre on a vertical line, the wall. Five lines start at the leftmost point P of the circle. "
       "Each one crosses the wall in one point and the circle in one more point. One line is marked with t = 1/2 on the "
       "wall and the point (3/5, 4/5) on the circle. A dashed vertical line touches the circle at P.")


@figure("g7-mrat-opening", size=(3.3, 3.0), alt=ALT)
def opening(c):
    c.segment((0, -1.45), (0, 1.5), color="ink", width=style.VECTOR)
    c.label((0, 1.5), "x = 0", pos="above", size="footnotesize")
    c.segment((-1, -1.2), (-1, 1.2), color="muted", width=style.CTRL, dash="dashed")
    c.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    for t in SLOPES:
        x, y = map(float, Q[t])
        end = max(x, 0) + 0.17
        c.segment((-1, 0), (end, float(t) * (end + 1)), color="ink", width=style.CTRL)
        c.point((x, y), color="accent")
        c.point((0, float(t)), color="ink", hollow=True)
    c.point((-1, 0), "P", pos="left")
    c.label((0, 0.5), r"t = \tfrac12", pos="below right", size="footnotesize", gap=3.5)
    c.label((0.6, 0.8), r"\left(\tfrac35, \tfrac45\right)", pos="above", size="footnotesize", gap=7)
