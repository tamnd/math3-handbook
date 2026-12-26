"""N12, Chapter 3, fig:spbd-multiplication. The multiplication form of -Delta on l^2(Z).

(a) g(theta) = 2 - 2 cos(theta) on [-pi, pi], with the level lambda = 1 reached at theta = -pi/3 and pi/3. (b) The
density 1/(pi sqrt(lambda (4 - lambda))) of the spectral measure of delta_0 (the arcsine law, mass 1) and the density
sqrt(lambda (4 - lambda))/pi of the spectral measure of y = delta_1 - delta_{-1} (mass |y|^2 = 2). The program checks
both masses by the substitution lambda = 2 - 2 cos(theta), and checks <y, A y> = 4 against the second density by a
midpoint sum. The arcsine density is drawn on [0.11, 3.89], so it stops near height 0.49.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = (np.arange(200000) + 0.5) * math.pi / 200000
LAM = 2 - 2 * np.cos(T)
DL = 2 * np.sin(T) * math.pi / 200000
SQ = np.sqrt(LAM * (4 - LAM))
assert abs(np.sum(DL / (math.pi * SQ)) - 1) < 1e-9
assert abs(np.sum(DL * SQ / math.pi) - 2) < 1e-9
Y = np.zeros(5)
Y[[1, 3]] = [-1, 1]
A = 2 * np.eye(5) - np.eye(5, k=1) - np.eye(5, k=-1)
assert abs(Y @ A @ Y - 4) < 1e-12 and abs(np.sum(DL * LAM * SQ / math.pi) - 4) < 1e-9
assert abs(math.acos(0.5) - math.pi / 3) < 1e-15

ALT = ("Two panels. Left: the valley 2 - 2 cos theta on [-pi, pi], with a horizontal dashed line at height 1 that "
       "meets the curve at -pi/3 and pi/3. Right: two densities on [0, 4]: the U-shaped arcsine density, solid, and a "
       "dashed half ellipse that is 0 at both ends and has its top 2/pi at lambda = 2.")


@figure("n12-spbd-multiplication", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def multiplication(a, b):
    a.axes(-math.pi, math.pi, 0, 4.2, xlabel=r"\theta", ylabel="g", xticks=[-math.pi, math.pi],
           xticklabels=[r"-\pi", r"\pi"], yticks=[1, 4], bare="y1")
    a.label((0, 1), "1", pos="above left", size="footnotesize")
    a.function(lambda t: 2 - 2 * math.cos(t), -math.pi, math.pi, n=200, color="ink")
    a.path([(-math.pi, 1), (math.pi, 1)], color="muted", width=0.5, dash="dashed")
    for s in (-1, 1):
        a.point((s * math.pi / 3, 1), color="ink", r=1.8)
        a.path([(s * math.pi / 3, 0), (s * math.pi / 3, 1)], color="muted", width=0.5, dash="dotted")
    a.label((math.pi / 3, 0), r"\pi/3", pos="below", size="scriptsize")
    b.axes(0, 4, 0, 1.05, xlabel=r"\lambda", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1])
    b.function(lambda x: 1 / (math.pi * math.sqrt(x * (4 - x))), 0.11, 3.89, n=300, color="series1", width=1.2)
    b.function(lambda x: math.sqrt(max(x * (4 - x), 0)) / math.pi, 0, 4, n=300, color="series2", width=1.2,
               dash="dashed")
    b.label((0.55, 0.62), r"\mu_{\delta_0}", pos="right", color="series1", size="scriptsize")
    b.label((2, 2 / math.pi), r"\mu_y", pos="above", color="series2", size="scriptsize")
    a.caption = r"$g(\theta)$ and the level $\lambda = 1$"
    b.caption = "the even and the odd density"
