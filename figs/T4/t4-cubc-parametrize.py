"""T4, Chapter 1, fig:cubc-parametrize. Lines through the node of y^2 = x^3 + x^2.

The line y = tx meets the node again at (t^2 - 1, t(t^2 - 1)). For t = 1/2, -1/2, 3/2, 2 this is (-3/4, -3/8),
(-3/4, 3/8), (5/4, 15/8) and (3, 6). The program checks these with exact fractions.
"""

from fractions import Fraction as F

from mhb.figlib import WIDE, figure, tint

SLOPES = [F(1, 2), F(-1, 2), F(3, 2), F(2)]
POINTS = [(t * t - 1, t * (t * t - 1)) for t in SLOPES]
assert POINTS == [(F(-3, 4), F(-3, 8)), (F(-3, 4), F(3, 8)), (F(5, 4), F(15, 8)), (F(3), F(6))]
for t, (x, y) in zip(SLOPES, POINTS):
    assert y * y == x ** 3 + x * x and y == t * x

ALT = ("The node y^2 = x^3 + x^2, with its loop over x from -1 to 0, and four solid segments of lines through the origin with "
       "slopes 1/2, -1/2, 3/2 and 2. They meet the curve again at (-3/4, -3/8) and (-3/4, 3/8) on the loop and at "
       "(5/4, 15/8) and (3, 6) on the right branch. The dashed lines y = x and y = -x are the tangents at the node.")

NAMES = [r"(-\tfrac34, -\tfrac38)", r"(-\tfrac34, \tfrac38)", r"(\tfrac54, \tfrac{15}8)", r"(3, 6)"]
POS = ["below", "above", "below right", "below right"]


@figure("t4-cubc-parametrize", size=(WIDE, 3.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(-1.6, 3.8, -7.4, 7.4, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[-6, 6], zero="", over=0.2)
    for s in (1, -1):
        c.segment((-0.4, -0.4 * s), (1.0, 1.0 * s), color=tint("ink", 0.6), width=0.5, dash="dashed")
    ts = [-2.1 + 4.2 * i / 400 for i in range(401)]
    c.curve([(t * t - 1, t * (t * t - 1)) for t in ts], color="accent")
    for t, (x, y), nm, pos in zip(SLOPES, POINTS, NAMES, POS):
        t, x, y = float(t), float(x), float(y)
        a, b = (x - 0.25, 0.45) if x < 0 else (-0.35, x + 0.3)
        c.segment((a, t * a), (b, t * b), color="ink", width=0.7)
        c.point((x, y), nm, pos=pos, color="ink", size="footnotesize")
    c.point((0, 0), color="ink")
