"""N7, Chapter 12, fig:lcvx-sin. sin(n x) tends to 0 as a distribution.

Left: sin(20 x) phi(x) with the envelopes +-phi, for phi(x) = psi((x - 0.5)/2), where psi is the bump of the
chapter, so phi has support [-1.5, 2.5]. Right: the pairings int sin(n x) phi(x) dx for n = 1, ..., 30, by Simpson's
rule. The program checks that the pairings are bounded by int |phi'| / n, the bound of one integration by parts.
"""

import math

from mhb.figlib import FULL, figure

A, B = -1.5, 2.5
NS = range(1, 31)


def psi(x):
    return math.exp(-1 / (1 - x * x)) if abs(x) < 1 else 0.0


def phi(x):
    return psi((x - 0.5) / 2)


def dphi(x):
    t = (x - 0.5) / 2
    return -2 * t / (1 - t * t) ** 2 * psi(t) / 2 if abs(t) < 1 else 0.0


def simpson(f, a, b, n=4000):
    h = (b - a) / n
    return (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n))) * h / 3


V1 = simpson(lambda x: abs(dphi(x)), A, B)
PAIR = {n: simpson(lambda x, n=n: math.sin(n * x) * phi(x), A, B) for n in NS}
assert all(abs(PAIR[n]) <= V1 / n + 1e-9 for n in NS)
assert abs(V1 - 2 * math.exp(-1)) < 1e-6
assert max(abs(PAIR[n]) for n in range(20, 31)) < 1e-3 < abs(PAIR[1])
PMAX = max(abs(v) for v in PAIR.values())

ALT = ("Two panels. Left: a fast wave with 20 oscillations per 2 pi, squeezed between a dashed hill and its "
       "mirror image below the axis, so it fills the hill shape with up and down strokes. Right: dots for the "
       "values of a sequence of integrals for n from 1 to 30. The first few dots are away from the axis, and the "
       "later dots lie close to 0.")


@figure("n7-lcvx-sin", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def sin_figure(a, b):
    a.axes(-2, 3, -0.45, 0.45, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[], origin=(0, 0), over=0.15,
           zero="", halo=True)
    a.function(phi, -2, 3, n=300, color="muted", dash="dashed")
    a.function(lambda x: -phi(x), -2, 3, n=300, color="muted", dash="dashed")
    a.function(lambda x: math.sin(20 * x) * phi(x), -2, 3, n=1500, color="series1", width=0.8)
    b.axes(0, 31, -PMAX * 1.15, PMAX * 1.15, xlabel="n", ylabel="", xticks=[1, 10, 20, 30], yticks=[],
           origin=(0, 0), over=1.5, zero="")
    for n in NS:
        b.point((n, PAIR[n]), r=1.4, color="series1")
