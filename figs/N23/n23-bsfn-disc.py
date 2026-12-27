"""N23, Chapter 9, fig:bsfn-disc. The function 1 - r^2 and the first sums of its Fourier-Bessel series of order 0."""

import math

from mhb.figlib import FULL, figure


def bessel(n, x):
    t, s, m = (x / 2) ** n / math.factorial(n), 0.0, 0
    while m < 60:
        s += t
        m += 1
        t *= -x * x / 4 / (m * (n + m))
    return s


def zero(a, b):
    for _ in range(60):
        c = (a + b) / 2
        a, b = (a, c) if bessel(0, a) * bessel(0, c) <= 0 else (c, b)
    return (a + b) / 2


J = [zero((k - 0.25) * math.pi - 0.4, (k - 0.25) * math.pi + 0.4) for k in (1, 2, 3)]
C = [8 / (j**3 * bessel(1, j)) for j in J]
assert all(abs(a - b) < 1e-8 for a, b in zip(C, (1.10802226122, -0.139777505298, 0.0454764706896)))


def part(n, r):
    return sum(C[k] * bessel(0, J[k] * r) for k in range(n))


XS = [j / 200 for j in range(201)]
assert [round(max(abs(part(n, r) - 1 + r * r) for r in XS), 3) for n in (1, 2, 3)] == [0.108, 0.032, 0.014]

ALT = ("Left: a thick parabola from the height 1 at r = 0 to 0 at r = 1. The dashed curve starts higher, at 1.11, and lies "
       "below the parabola for r above 0.48. The dotted curve is close to the parabola. Right: three waves that get lower from "
       "one term to three terms. They start at 0.108, minus 0.032 and 0.014, and all of them end at 0.")


@figure("n23-bsfn-disc", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT, panels=2, share=False)
def disc(left, right):
    left.axes(0, 1, 0, 1.15, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05, zero="0")
    left.path([(r, 1 - r * r) for r in XS], color="muted", width=2.4)
    left.path([(r, part(1, r)) for r in XS], color="series1", width=1.0, dash="dashed")
    left.path([(r, part(2, r)) for r in XS], color="series2", width=1.0, dash="dotted")
    right.axes(0, 1, -0.07, 0.12, xlabel="r", ylabel="", xticks=[0.5, 1], yticks=[-0.05, 0.05, 0.1], over=0.02, zero="", origin=(0, -0.07))
    right.segment((0, 0), (1, 0), color="muted", width=0.5)
    for n, color, dash, at, pos in ((1, "series1", "dashed", 0.22, "above right"), (2, "series2", "dotted", 0.05, "below right"),
                                    (3, "ink", None, 0.04, "above right")):
        pts = [(r, part(n, r) - 1 + r * r) for r in XS]
        if dash:
            right.path(pts, color=color, width=1.1, dash=dash)
        else:
            right.path(pts, color=color, width=0.9)
        right.label((at, part(n, at) - 1 + at * at), str(n), pos=pos, size="footnotesize", color=color, gap=2)
