"""N8, Chapter 4, fig:fwrk-wirtinger. The function |theta| - pi/2 of mean 0 and its derivative.

f(theta) = |theta| - pi/2 on [-pi, pi] has mean 0 and ||f||_2^2 = pi^2/12, so ||f||_2 = 0.90690, while f' = -1 on
(-pi, 0) and 1 on (0, pi) has ||f'||_2 = 1. Its coefficients are -2/(pi n^2) for odd n, so the part with n = +-1 is
-(4/pi) cos(theta), which carries the share 8/pi^2 = 0.81057 of ||f'||_2^2. The program computes the norms and the
coefficients by the midpoint rule with 20000 points.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]


def f(t):
    return abs(t) - PI / 2


assert abs(sum(f(t) for t in MID) / M) < 1e-9
NORM = math.sqrt(sum(f(t) ** 2 for t in MID) / M)
assert round(NORM, 5) == 0.90690 and abs(NORM - PI / math.sqrt(12)) < 1e-8
for n in range(1, 8):
    c = sum(f(t) * cmath.exp(-1j * n * t) for t in MID) / M
    assert abs(c - (-2 / (PI * n * n) if n % 2 else 0)) < 1e-8
assert round(8 / PI ** 2, 5) == 0.81057


def first(t):
    return -4 / PI * math.cos(t)


ALT = ("On the interval from -pi to pi: the solid V-shaped graph of |theta| - pi/2, from pi/2 at the ends down to "
       "-pi/2 at 0; its dashed derivative, -1 on the left half and 1 on the right half; the dotted cosine curve "
       "-(4/pi) cos theta, close to the V; and two thin horizontal lines over the left half, at the heights 0.90690 "
       "and 1, that mark the norms of f and f'.")


@figure("n8-fwrk-wirtinger", size=(FULL * 0.95, 2.1), aspect="auto", alt=ALT)
def wirtinger(c):
    c.axes(-PI - 0.1, PI + 0.4, -1.75, 1.75, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
           xticklabels=[r"-\pi", r"\pi"], yticks=[-1, 1], over=0.3, zero="", halo=("y-1",))
    c.segment((-PI, NORM), (0, NORM), color="muted", width=0.4)
    c.segment((-PI, 1), (0, 1), color="muted", width=0.4)
    c.label((-PI, NORM), r"\lVert f \rVert_2", pos="below left", size="scriptsize", gap=3)
    c.label((-PI, 1), r"\lVert f' \rVert_2", pos="above left", size="scriptsize", gap=3)
    c.function(first, -PI, PI, n=300, color="series3", width=0.8, dash="dotted")
    c.path([(-PI, -1), (0, -1)], color="series2", width=0.8, dash="dashed")
    c.path([(0, 1), (PI, 1)], color="series2", width=0.8, dash="dashed")
    c.path([(-PI, f(-PI)), (0, f(0)), (PI, f(PI))], color="series1", width=1.2)
    c.label((-2.2, f(-2.2)), "f", pos="above right", size="scriptsize", color="series1", gap=3)
    c.label((-1.6, -1), "f'", pos="below", size="scriptsize", color="series2", gap=3)
    c.label((0.9, first(0.9)), r"-\tfrac{4}{\pi} \cos\theta", pos="below right", size="scriptsize",
            color="series3", gap=3)
