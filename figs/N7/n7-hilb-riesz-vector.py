"""N7, Chapter 2, fig:hilb-riesz-vector. The vector of a functional in the plane and in H_0^1.

Left: f(x) = 3 x_1 + 4 x_2 = <y, x> with y = (3, 4). Its kernel is the line spanned by (4, -3), and the level line
f = c lies at the distance c/5 from 0. Right: on H_0^1 with <u, v> = int u' v', the functional u -> u(a) has the vector
G_a(x) = min(x, a) - a x, a tent with the top a(1 - a) at x = a and ||G_a||^2 = a(1 - a). The program checks
<G_a, u> = u(a) by a midpoint rule for u = x(1 - x) and u = sin(pi x), and the norms of the G_a.
"""

import math

from mhb.figlib import FULL, figure

Y = (3, 4)
assert 3 * 4 + 4 * (-3) == 0                      # (4, -3) spans the kernel
for c in (5, 10):
    foot = (c * 3 / 25, c * 4 / 25)                 # the point of the level line nearest to 0
    assert abs(3 * foot[0] + 4 * foot[1] - c) < 1e-12 and abs(math.hypot(*foot) - c / 5) < 1e-12

AS = (0.25, 0.5, 0.75)
NAMES = ("G_{1/4}", "G_{1/2}", "G_{3/4}")


def G(a):
    return lambda x: min(x, a) - a * x


def dG(a, x):
    return (1 - a) if x < a else -a


M = 8000
MID = [(i + 0.5) / M for i in range(M)]
for a in AS:
    assert abs(G(a)(a) - a * (1 - a)) < 1e-15
    assert abs(sum(dG(a, x) ** 2 for x in MID) / M - a * (1 - a)) < 1e-12
    for u, du in ((lambda x: x * (1 - x), lambda x: 1 - 2 * x),
                  (lambda x: math.sin(math.pi * x), lambda x: math.pi * math.cos(math.pi * x))):
        assert abs(sum(dG(a, x) * du(x) for x in MID) / M - u(a)) < 1e-6

ALT = ("Two panels. Left: in the plane, the arrow y = (3, 4) from the origin, the kernel of f, a line through the "
       "origin at a right angle to y, and two parallel level lines f = 5 and f = 10 at the distances 1 and 2 from the "
       "origin. Right: on the interval from 0 to 1, three tents G_a for a = 1/4, 1/2 and 3/4, each zero at both ends "
       "with its top at x = a, of the heights 3/16, 1/4 and 3/16.")


def line(c, lo, hi):
    """The part of the line 3 x_1 + 4 x_2 = c with x_1 in [lo, hi]."""
    return [(x, (c - 3 * x) / 4) for x in (lo, hi)]


@figure("n7-hilb-riesz-vector", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def riesz_vector(left, right):
    left.aspect = "equal"           # the right angle must look right
    left.axes(-2.2, 4.0, -1.6, 4.4, xlabel="x_1", ylabel="x_2", xticks=[], yticks=[], over=0.2, zero="")
    left.path(line(0, -1.6, 2.0), color="ink", width=0.9)
    left.path(line(5, -1.0, 3.2), color="series2", width=0.7, dash="dashed")
    left.path(line(10, 0.6, 3.3), color="series2", width=0.7, dash="dashed")
    left.arrow((0, 0), Y, color="series1", width=1.1)
    left.right_angle((0, 0), (4, -3), Y, s=5)
    left.label(Y, "y", pos="right", color="series1", size="footnotesize", gap=3)
    left.label((2.0, -1.5), "f = 0", pos="right", size="scriptsize", gap=2)
    left.label((-1.0, 2.0), "f = 5", pos="above left", color="series2", size="scriptsize", gap=2)
    left.label((0.6, 2.05), "f = 10", pos="above", color="series2", size="scriptsize", gap=2)
    left.caption = "$f(x) = 3x_1 + 4x_2$"
    right.axes(0, 1.05, 0, 0.3, xlabel="x", ylabel="", xticks=[0.25, 0.5, 0.75, 1],
               xticklabels=[r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"], yticks=[0.1875, 0.25],
               yticklabels=[r"\tfrac{3}{16}", r"\tfrac14"], over=0.02)
    dashes = ("dashed", "solid", "dotted")
    for k, a in enumerate(AS):
        right.path([(0, 0), (a, a * (1 - a)), (1, 0)], color=f"series{k + 1}", width=0.9, dash=dashes[k])
        right.label((a, a * (1 - a)), NAMES[k], pos="above", color=f"series{k + 1}", size="scriptsize", gap=1.5)
    right.caption = "the vectors $G_a$ of $f \\mapsto f(a)$"
