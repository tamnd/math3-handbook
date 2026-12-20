"""C4, Chapter 6, fig:gdes-armijo. The Armijo condition along the first step of gradient descent on
f(x, y) = (x^2 + 10 y^2)/2 from (10, 1).

The gradient at (10, 1) is g = (10, 10), with ||g||^2 = 200, and f(10, 1) = 55. Along the ray,
phi(t) = f((10, 1) - t g) = 50 (1 - t)^2 + 5 (1 - 10 t)^2 = 55 - 200 t + 550 t^2. The tangent line at t = 0 is
55 - 200 t, and the Armijo line with c = 1/2 is 55 - 100 t. The condition phi(t) <= 55 - 100 t holds exactly for
0 <= t <= 2/11, and 2/11 is also the minimizer of phi: for a quadratic and c = 1/2 the accepted interval ends at the
exact line search step. Backtracking from t0 = 1 with beta = 1/2 tries 1, 1/2, 1/4 (rejected) and accepts 1/8, the
first step of the test TestBacktracking. The program checks these facts in exact arithmetic."""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure


def phi(t):
    x, y = 10 - 10 * t, 1 - 10 * t
    return (x * x + 10 * y * y) / 2


def armijo(t):
    return 55 - Fr(1, 2) * t * 200


for t in (Fr(0), Fr(1, 3), Fr(1), Fr(2, 11)):
    assert phi(t) == 55 - 200 * t + 550 * t * t
T = [Fr(1, 2 ** j) for j in range(4)]
assert [phi(t) <= armijo(t) for t in T] == [False, False, False, True]
assert phi(Fr(2, 11)) == armijo(Fr(2, 11)) and all(phi(Fr(2, 11) + Fr(1, 1000)) > armijo(Fr(2, 11) + Fr(1, 1000))
                                                   for _ in (0,))
assert phi(Fr(1)) == 405 and phi(Fr(1, 2)) == Fr(185, 2)
TA = 2 / 11


def fl(t):
    return float(phi(Fr(t)))


ALT = ("A parabola phi(t) that starts at 55 at t = 0, falls to a minimum near t = 0.18 and rises to 92.5 at t = 0.5. "
       "A thin straight line, the tangent at t = 0, falls steeply. A dashed straight line falls half as fast; the "
       "parabola lies under it from t = 0 to t = 2/11, an interval drawn thick on the t axis. Dots on the parabola "
       "at t = 1/2 and 1/4 lie above the dashed line, and the dot at t = 1/8 lies below it.")


@figure("c4-gdes-armijo", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def armijo_fig(c):
    c.view(-0.07, 0.66, -12, 112)
    c.axes(0, 0.58, 0, 100, xlabel="t", ylabel="", xticks=[0.125, 0.25, 0.5],
           xticklabels=[r"\tfrac18", r"\tfrac14", r"\tfrac12"], yticks=[55], over=0.03)
    c.function(fl, 0, 0.56, ymax=100)
    c.segment((0, 55), (0.275, 0), color="muted", width=0.6)
    c.segment((0, 55), (0.55, 0), color="ink", width=0.8, dash="dashed")
    c.segment((0, 0), (TA, 0), color="accent", width=2.4)
    c.helper((TA, fl(TA)), (TA, 0))
    for t in T[1:]:
        c.point((float(t), fl(t)), color="ink" if t != T[3] else "accent")
    c.label((TA, 0), r"\tfrac{2}{11}", pos="above right", size="footnotesize", color="accent")
    c.label((0.40, 70), r"\varphi(t)", pos="left", color="accent")
    c.label((0.45, 10), r"f(x) - \tfrac12 t \lVert g \rVert^2", pos="above right", size="footnotesize")
    c.label((0.285, 1), r"f(x) - t \lVert g \rVert^2", pos="above right", size="footnotesize", color="muted")
