"""N8, Chapter 8, fig:tdis-sign. The sign function and its transform.

Left: sgn(x) and e^(-eps|x|) sgn(x) for eps = 1/2. Right: the transforms divided by -i, which are 1/(pi xi) and
4 pi xi/(eps^2 + 4 pi^2 xi^2). The program checks the second formula by Simpson's rule at xi = 0.3, and its maximum
1/eps = 2 at xi = eps/(2 pi).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
EPS = 0.5


def damped(x):
    return math.exp(-EPS * abs(x)) * (1 if x > 0 else -1)


def tr(xi):
    return 4 * PI * xi / (EPS ** 2 + 4 * PI ** 2 * xi ** 2)


M, A = 40000, 60.0
H = A / M
S = sum((1 if j in (0, M) else 4 if j % 2 else 2) * math.exp(-EPS * j * H) * math.sin(2 * PI * 0.3 * j * H)
        for j in range(M + 1)) * H / 3
assert abs(2 * S - tr(0.3)) < 1e-9
assert abs(tr(EPS / (2 * PI)) - 1 / EPS) < 1e-12

ALT = ("Two panels. Left: the sign function, equal to -1 for negative x and 1 for positive x, and a dashed curve that "
       "starts at 1 and -1 near 0 and decays to 0 on both sides. Right: the solid hyperbola 1/(pi xi) with two "
       "branches, and a dashed odd curve through 0 that has a peak of height 2 near xi = 0.08 and then follows the "
       "hyperbola.")
assert round(EPS / (2 * PI), 2) == 0.08


@figure("n8-tdis-sign", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def sign(left, right):
    left.axes(-4, 4, -1.3, 1.3, xlabel="x", ylabel="", xticks=[-2, 2], yticks=[1], over=0.25)
    left.segment((-4, -1), (0, -1), color="accent", width=1.2)
    left.segment((0, 1), (4, 1), color="accent", width=1.2)
    left.point((0, 1), hollow=True, color="accent")
    left.point((0, -1), hollow=True, color="accent")
    left.function(damped, -4, -1e-6, n=100, color="ink", dash="dashed", width=1.0)
    left.function(damped, 1e-6, 4, n=100, color="ink", dash="dashed", width=1.0)
    right.axes(-1, 1, -3.4, 3.4, xlabel=r"\xi", ylabel="", xticks=[0.5], xticklabels=[r"\frac12"], yticks=[2], over=0.08)
    lo = 1 / (PI * 3.3)
    right.function(lambda x: 1 / (PI * x), -1, -lo, n=200, color="accent", width=1.2)
    right.function(lambda x: 1 / (PI * x), lo, 1, n=200, color="accent", width=1.2)
    right.function(tr, -1, 1, n=600, color="ink", dash="dashed", width=1.0)
    left.label((0.05, -1), "-1", pos="right", size="footnotesize")
    right.tick((-0.5, 0), direction=(0, 1))
    right.label((-0.5, 0), r"-\frac12", pos="above", size="footnotesize")
    right.tick((0, -2), direction=(1, 0))
    right.label((0.0, -2), "-2", pos="right", size="footnotesize")
    left.label((2.3, 1), r"\operatorname{sgn}(x)", pos="above", size="footnotesize", color="accent")
    left.label((2.0, 0.42), r"e^{-|x|/2}", pos="above right", size="footnotesize")
    right.label((0.17, 2.1), r"\frac{1}{\pi \xi}", pos="right", size="footnotesize", color="accent")
