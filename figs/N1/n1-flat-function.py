"""N1, Chapter 9, fig:tay-flat-function. The function exp(-1/x^2), with all derivatives 0 at 0.

(a) the graph on [-4, 4], with the dashed asymptote y = 1. (b) the graph on [-0.6, 0.6], flat near 0.
The program checks the bound exp(-1/x^2) < m! x^(2m) of the text for a few m and x.
"""

from math import exp, factorial

from mhb.figlib import FULL, figure, style


def f(x):
    return exp(-1 / x**2) if x != 0 else 0.0


for m in range(0, 6):
    for x in (0.1, 0.3, 0.6, 1, 2, 4):
        assert f(x) < factorial(m) * x ** (2 * m)
assert f(0.6) < 0.07 and f(0.3) < 1e-4


@figure("n1-flat-function", size=(FULL, 2.3), panels=2, cols=2, share=False, aspect="auto", alt="Left, a curve that lies on the x-axis near the origin and rises on both sides toward a dashed horizontal line at height 1. Right, an enlarged view near the origin: the curve stays on the axis over a wide middle part and lifts off only near the ends.")
def flat(a, b):
    a.axes(-4.4, 4.4, -0.15, 1.2, xticks=[-4, -2, 2, 4], yticks=[1])
    for x0, x1 in ((-4.2, -0.6), (0, 4.2)):
        a.segment((x0, 1), (x1, 1), color="muted", width=style.CONSTR, dash="dashed")
    a.function(f, -4, 4, n=800, color="ink", width=style.CURVE)
    b.axes(-0.66, 0.66, -0.01, 0.075, xticks=[-0.5, 0.5], yticks=[0.05], xticklabels=["-0.5", "0.5"], yticklabels=["0.05"])
    b.function(f, -0.6, 0.6, n=800, color="ink", width=style.CURVE)
    a.caption = r"$-4 \le x \le 4$"
    b.caption = r"$-0.6 \le x \le 0.6$"
