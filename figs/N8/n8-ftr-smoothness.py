"""N8, Chapter 5, fig:ftr-smoothness. Smoothness against decay: e^{-|x|} and e^{-pi x^2} and their transforms.

(a) The two functions on [-3, 3]. (b) log10 of the transforms 2/(1 + 4 pi^2 xi^2) (solid) and e^{-pi xi^2} (dashed)
on [0, 3], in a frame from 10^{-4} to 10. At xi = 3 the first is 0.0056 and the second is 5.3e-13, below the frame;
the dashed curve leaves the frame at xi = sqrt(4 ln 10/pi) = 1.712. The program checks both transforms at xi = 0.5, 3
by the midpoint rule, and xi^2 times the first transform at xi = 3, 30, 300 against 1/(2 pi^2).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
L = math.log10


def g1(xi):
    return 2 / (1 + 4 * PI * PI * xi * xi)


def g2(xi):
    return math.exp(-PI * xi * xi)


def mid(fun, a, b, m):
    h = (b - a) / m
    return sum(fun(a + (k + 0.5) * h) for k in range(m)) * h


for xi in (0.5, 3):
    assert abs(mid(lambda x: math.exp(-abs(x)) * math.cos(2 * PI * x * xi), -40, 40, 400000) - g1(xi)) < 1e-6
    assert abs(mid(lambda x: math.exp(-PI * x * x) * math.cos(2 * PI * x * xi), -8, 8, 20000) - g2(xi)) < 1e-14
assert round(g1(3), 4) == 0.0056 and f"{g2(3):.1e}" == "5.3e-13"
for xi in (3, 30, 300):
    assert abs(xi * xi * g1(xi) * 2 * PI * PI - 1) < 0.003
X1 = math.sqrt(4 * math.log(10) / PI)
assert round(X1, 3) == 1.712 and abs(L(g2(X1)) + 4) < 1e-12

ALT = ("Two panels. Left: the peak e^-|x| with a corner at 0 and the smooth Gaussian e^(-pi x^2). Right, on a "
       "logarithmic scale from 10^-4 to 10 over xi from 0 to 3: the transform of e^-|x| falls slowly, to about "
       "0.0056 at xi = 3, while the transform of the Gaussian falls as a parabola and leaves the frame at "
       "xi = 1.712.")


@figure("n8-ftr-smoothness", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def smoothness(left, right):
    left.axes(-3.1, 3.1, 0, 1.1, xlabel="x", ylabel="", xticks=[-3, -1, 1, 3], yticks=[1], halo=True, over=0.15)
    left.function(lambda x: math.exp(-abs(x)), -3, 3, n=400, color="series1", width=0.9)
    left.function(lambda x: math.exp(-PI * x * x), -3, 3, n=400, color="series2", width=0.9, dash="dashed")
    left.caption = r"$e^{-|x|}$, $e^{-\pi x^2}$"
    right.axes(0, 3.1, -4, 1, xlabel=r"\xi", ylabel="", xticks=[1, 2, 3], yticks=[-4, -3, -2, -1, 0, 1],
               yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1", "10"], halo=True, over=0.15, zero="",
               origin=(0, -4))
    right.function(lambda t: L(g1(t)), 0, 3, n=300, color="series1", width=0.9)
    right.function(lambda t: L(g2(t)), 0, X1, n=300, color="series2", width=0.9, dash="dashed")
    right.caption = r"$\log_{10} \hat f$"
