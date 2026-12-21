"""N8, Chapter 1, fig:fser-circle. A function on [-pi, pi] and the same function on the circle.

The function is f(theta) = 1 + 0.5 cos(theta) + 0.3 sin(2 theta), which has period 2 pi, so f(-pi) = f(pi) = 0.5. On the
right the point e^{i theta} of the circle carries the value f(theta), drawn at the distance 1 + 0.4 f(theta) from the
centre. The ends -pi and pi of the interval go to the one point -1 of the circle. The program checks f(-pi) = f(pi) = 0.5,
and that f stays between 0.2 and 1.8, so that the drawn curve stays outside the circle.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def f(t):
    return 1 + 0.5 * math.cos(t) + 0.3 * math.sin(2 * t)


def lift(t):
    rho = 1 + 0.4 * f(t)
    return (rho * math.cos(t), rho * math.sin(t))


assert abs(f(-PI) - f(PI)) < 1e-12 and abs(f(PI) - 0.5) < 1e-12
VALUES = [f(-PI + 2 * PI * i / 2000) for i in range(2001)]
assert 0.2 < min(VALUES) and max(VALUES) < 1.8

ALT = ("Two panels. Left: the graph of a function f over the interval from -pi to pi; its values at the two ends are "
       "equal. Right: the unit circle, with the same function drawn as a closed curve outside it: the point at angle "
       "theta carries the value f(theta). The two ends -pi and pi of the interval both go to the point -1 of the "
       "circle, where the curve closes up.")


@figure("n8-fser-circle", size=(FULL * 0.9, 2.0), panels=2, share=False, aspect="auto", ratios=(1.5, 1), alt=ALT)
def circle(left, right):
    left.axes(-PI - 0.1, PI + 0.5, 0, 2.0, xlabel=r"\theta", ylabel="", xticks=[-PI, 0, PI],
              xticklabels=[r"-\pi", "0", r"\pi"], yticks=[1], over=0.3, zero="", origin=(-PI - 0.1, 0))
    left.function(f, -PI, PI, n=400, color="series1", width=1.2)
    left.point((-PI, f(-PI)), color="series2")
    left.point((PI, f(PI)), color="series2")
    left.label((0.6, f(0.6)), "f", pos="above", size="scriptsize", color="series1", gap=3)
    left.caption = r"$f$ on $[-\pi, \pi]$"
    right.view(-1.95, 1.95, -1.75, 1.75)
    right.circle((0, 0), 1.0, color="ink", width=0.6)
    right.path([lift(-PI + 2 * PI * i / 400) for i in range(401)], color="series1", width=1.2)
    right.point((-1, 0), label="-1", pos="right", color="series2", size="footnotesize")
    right.point((1, 0), label="1", pos="left", color="ink", size="footnotesize")
    right.helper((-1, 0), lift(PI))
    right.caption = r"$f$ on the circle"
