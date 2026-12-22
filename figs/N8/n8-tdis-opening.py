"""N8, Chapter 8, fig:tdis-opening. Gaussians that shrink to a point mass, and their transforms.

G_d(x) = d^(-1/2) e^(-pi x^2/d) for d = 1, 1/4, 1/16 has the heights 1, 2, 4 and the area 1. Its transform is
e^(-pi d xi^2). The program checks the heights, the areas by the trapezoid rule, and the transform at xi = 0.7.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
DELTAS = [1.0, 0.25, 0.0625]


def g(d, x):
    return math.exp(-PI * x * x / d) / math.sqrt(d)


def ghat(d, xi):
    return math.exp(-PI * d * xi * xi)


assert [g(d, 0) for d in DELTAS] == [1, 2, 4]
for d in DELTAS:
    h = 0.005
    assert abs(sum(g(d, j * h) for j in range(-1600, 1601)) * h - 1) < 1e-9
    assert abs(sum(g(d, j * h) * math.cos(2 * PI * 0.7 * j * h) for j in range(-1600, 1601)) * h - ghat(d, 0.7)) < 1e-9

ALT = ("Two panels. Left: three bell curves centred at 0 with the heights 1, 2 and 4; the higher ones are narrower. "
       "Right: their transforms, three bell curves of height 1; the transform of the narrowest curve is the widest "
       "and is close to the constant 1 near 0.")

STYLE = [("muted", "dashed"), ("ink", "solid"), ("accent", "solid")]
NAMES = [r"\delta=1", r"\delta=\frac14", r"\delta=\frac1{16}"]


@figure("n8-tdis-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-1.5, 1.5, 0, 4.3, xlabel="x", ylabel="", xticks=[-1, 0, 1], yticks=[1, 2, 4], over=0.15,
              origin=(-1.5, 0))
    right.axes(-3, 3, 0, 1.15, xlabel=r"\xi", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[1], over=0.25,
               origin=(-3, 0))
    for d, (color, dash) in zip(DELTAS, STYLE):
        left.function(lambda x, d=d: g(d, x), -1.5, 1.5, n=400, color=color, dash=dash, width=1.1)
        right.function(lambda x, d=d: ghat(d, x), -3, 3, n=300, color=color, dash=dash, width=1.1)
    left.label((0.14, 3.3), NAMES[2], pos="right", size="footnotesize", color="accent")
    left.label((0.27, 1.75), NAMES[1], pos="right", size="footnotesize")
    left.label((0.62, 0.75), NAMES[0], pos="right", size="footnotesize", color="muted")
    right.label((1.45, 0.72), NAMES[2], pos="right", size="footnotesize", color="accent")
    right.label((1.42, 0.25), NAMES[1], pos="right", size="footnotesize")
    right.label((0.82, 0.1), NAMES[0], pos="left", size="footnotesize", color="muted")
