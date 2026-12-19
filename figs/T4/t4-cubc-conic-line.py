"""T4, Chapter 1, fig:cubc-conic-line. Lines through (-1, 0) meet the unit circle in rational points.

The line through (-1, 0) with slope t meets x^2 + y^2 = 1 again at ((1 - t^2)/(1 + t^2), 2t/(1 + t^2)). For
t = 1/3, 1/2, 2, -1/2 this is (4/5, 3/5), (3/5, 4/5), (-3/5, 4/5), (3/5, -4/5). The program checks this.
"""

from fractions import Fraction as F

from mhb.figlib import HALF, figure, tint

SLOPES = [F(1, 3), F(1, 2), F(2), F(-1, 2)]
POINTS = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in SLOPES]
assert POINTS == [(F(4, 5), F(3, 5)), (F(3, 5), F(4, 5)), (F(-3, 5), F(4, 5)), (F(3, 5), F(-4, 5))]
for t, (x, y) in zip(SLOPES, POINTS):
    assert x * x + y * y == 1 and y == t * (x + 1)

ALT = ("The unit circle with the point (-1, 0) marked. Four lines leave this point with slopes 1/3, 1/2, 2 and "
       "-1/2 and meet the circle again at (4/5, 3/5), (3/5, 4/5), (-3/5, 4/5) and (3/5, -4/5), which are marked "
       "and labelled.")

NAMES = [r"(\tfrac45, \tfrac35)", r"(\tfrac35, \tfrac45)", r"(-\tfrac35, \tfrac45)", r"(\tfrac35, -\tfrac45)"]
POS = ["right", "above right", "above left", "below right"]


@figure("t4-cubc-conic-line", size=(HALF + 0.7, 2.7), alt=ALT)
def plot(c):
    c.axes(-1.35, 1.35, -1.25, 1.25, xticks=[], yticks=[], zero="", over=0.15)
    c.circle((0, 0), 1.0, color="accent", width=0.9)
    for t, (x, y), name, pos in zip(SLOPES, POINTS, NAMES, POS):
        x, y, t = float(x), float(y), float(t)
        x1 = x + 0.12 if t * t < 2 else x + 0.06
        c.segment((-1, 0), (x1, t * (x1 + 1)), color=tint("ink", 0.7), width=0.6)
        c.point((x, y), name, pos=pos, color="ink", size="footnotesize")
    c.point((-1, 0), r"(-1, 0)", pos="below left", color="accent", size="footnotesize")
