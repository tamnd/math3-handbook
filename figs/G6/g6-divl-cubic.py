"""G6, Chapter 5, fig:divl-cubic. Three points of the cubic y^2 = 4x^3 - 4x on a line, and the opposite of one.

The points a and b lie on the oval at x = -0.95 and x = -0.3, and the line through them meets the cubic again in c.
The program computes c from the sum of the x-coordinates, which is the square of the slope divided by 4, checks that
c is on the cubic and on the line, and draws -c = (x, -y). The two axes have different scales.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return 4 * x ** 3 - 4 * x


A = (-0.95, math.sqrt(f(-0.95)))
B = (-0.3, math.sqrt(f(-0.3)))
M = (B[1] - A[1]) / (B[0] - A[0])
CX = M * M / 4 - A[0] - B[0]
C = (CX, A[1] + M * (CX - A[0]))
assert abs(C[1] ** 2 - f(C[0])) < 1e-12 and C[0] > 1

ALT = ("Axes x and y with a cubic curve of two parts, an oval between x = -1 and 0 and a branch that opens to the "
       "right from x = 1. A solid line goes through a and b on the oval and c on the upper arm of the branch. A "
       "dashed vertical line goes through c and through minus c on the lower arm.")


@figure("g6-divl-cubic", size=(FULL * 0.62, 2.3), alt=ALT)
def plot(c):
    c.axes(-1.3, 1.85, -3.3, 3.3, xticks=[], yticks=[], over=0.15, zero="")
    t = np.linspace(0, 2 * math.pi, 241)
    xs = -0.5 + 0.5 * np.cos(t)
    c.curve([(x, math.copysign(math.sqrt(max(0.0, f(x))), math.sin(s))) for x, s in zip(xs, t)], color="accent")
    s = np.linspace(-0.81, 0.81, 161)                      # x = 1 + s^2 on the branch
    c.curve([(1 + u * u, math.copysign(math.sqrt(max(0.0, f(1 + u * u))), u)) for u in s], color="accent")
    for x in (-1, 1):
        c.point((x, 0), str(x), pos="below left", r=1.3, size="footnotesize")
    line = lambda x: (x, A[1] + M * (x - A[0]))
    c.segment(line(-1.3), line(1.75), color="ink", width=0.9)
    c.segment((CX, -3.2), (CX, 3.2), color="ink", width=0.7, dash="dashed")
    c.point(A, "a", pos="above left", r=2.0, size="footnotesize")
    c.point(B, "b", pos="above", r=2.0, size="footnotesize", gap=5)
    c.point(C, "c", pos="above left", r=2.0, size="footnotesize", gap=4)
    c.point((CX, -C[1]), "-c", pos="left", r=2.0, size="footnotesize", gap=5)
    c.aspect = "auto"
