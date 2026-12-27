"""N23, Chapter 12, fig:chba-mean. Best approximation in the mean for cubic polynomials.

Left: U_4 and its sign. Right: x^4 and (12 x^2 - 1)/16. The program checks the zeros of U_4, that x^4 - (12 x^2 - 1)/16 is U_4/16, and that
the integral of the sign times x^j is 0 for j = 0 to 3.
"""

import math

from mhb.figlib import FULL, figure

Z = [math.cos(k * math.pi / 5) for k in range(4, 0, -1)]


def U4(x):
    return 16 * x ** 4 - 12 * x * x + 1


def p(x):
    return (12 * x * x - 1) / 16


assert max(abs(U4(z)) for z in Z) < 1e-12 and abs(Z[3] - 0.8090) < 1e-4 and abs(Z[2] - 0.3090) < 1e-4
assert all(abs(x ** 4 - p(x) - U4(x) / 16) < 1e-14 for x in (-0.7, 0.2, 0.9))
CUTS = [-1.0, *Z, 1.0]
for _j in range(4):
    assert abs(sum((-1) ** i * (b ** (_j + 1) - a ** (_j + 1)) for i, (a, b) in enumerate(zip(CUTS, CUTS[1:])))) < 1e-12

ALT = ("Left: a solid curve with the value 5 at both ends, two valleys of depth minus 1.25 and a top of height 1 at 0. A dashed step line "
       "has the value 1 or minus 1 and changes at the four zeros of the curve. Right: a solid curve that is 0 at 0 and 1 at both "
       "ends, and a dashed parabola from minus 0.06 at 0 to 0.69 at the ends. They cross at four dots.")


@figure("n23-chba-mean", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def mean(left, right):
    left.axes(-1.08, 1.02, -1.5, 5.28, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, 0, 1, 3, 5],
           over=0.12, zero="", origin=(-1.08, -1.5))
    left.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    step = []
    for i, (a, b) in enumerate(zip(CUTS, CUTS[1:])):
        step += [(a, (-1) ** i), (b, (-1) ** i)]
    left.polyline(step, color="series2", width=1.0, dash="dashed")
    left.function(U4, -1, 1, n=300, color="series1", width=1.3)
    left.points([(z, 0) for z in Z], color="series1", r=1.7)
    right.axes(-1.08, 1.02, -0.12, 1.03, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 0.5, 1],
           over=0.05, zero="", origin=(-1.08, -0.12))
    right.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    right.function(p, -1, 1, n=200, color="series2", width=1.0, dash="dashed")
    right.function(lambda x: x ** 4, -1, 1, n=200, color="series1", width=1.3)
    right.points([(z, z ** 4) for z in Z], color="series1", r=1.7)
