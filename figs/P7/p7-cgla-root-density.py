"""P7, Chapter 10, fig:cgla-root-density. The square root of a density at a parameter and at a near one: the Laplace law with the
shift 0.4 and the first-order change (t/2) sgn(x) sqrt p_0, and the uniform laws on (0, 1) and (0, 1.2) with the new mass.
"""

from math import exp, sqrt

from mhb.figlib import FULL, figure, tint

T = 0.4


def root(x):
    return sqrt(0.5 * exp(-abs(x)))


def guess(x):
    return root(x) * (1 + T / 2 * (1 if x > 0 else -1))


STEP = 0.001
XS = [-30 + STEP * (i + 0.5) for i in range(60000)]
exact = 2 - (2 + T) * exp(-T / 2) - T * T / 2 * exp(-T / 2) + T * T / 4
assert abs(sum((root(x - T) - guess(x)) ** 2 for x in XS) * STEP - exact) < 1e-4

ALT = ("(a) A solid curve with a corner at its top at 0, and the same curve, dashed, with its top at 0.4. A dotted curve is close to the "
       "dashed one on both sides and jumps at 0. (b) A solid horizontal line at the height 1 from 0 to 1, and a dashed one a little "
       "lower from 0 to 1.2. The area under the dashed line from 1 to 1.2 is tinted.")


@figure("p7-cgla-root-density", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def root_density(a, b):
    a.axes(-3.5, 3.9, 0, 0.9, xlabel="x", ylabel="", xticks=[-2, 0, 0.4, 2], xticklabels=["-2", "0", "0.4", "2"], yticks=(),
           over=0.06, zero="")
    left = [-3.5 + 0.05 * i for i in range(71)]
    right = [0.05 * i for i in range(79)]
    a.curve([(x, root(x)) for x in left + right[1:]])
    a.curve([(x + 0.4, root(x)) for x in [-3.9 + 0.05 * i for i in range(79)] + right[1:71]], color="ink", dash="dashed", width=0.9)
    a.curve([(x, root(x) * (1 - T / 2)) for x in left], color="ink", dash="dotted", width=1.1)
    a.curve([(x, root(x) * (1 + T / 2)) for x in right], color="ink", dash="dotted", width=1.1)
    low = 1 / sqrt(1.2)
    b.axes(0, 1.5, 0, 1.15, xlabel="x", ylabel="", xticks=[1, 1.2], yticks=[0.5, 1], over=0.08, zero="0")
    b.polygon([(1, 0), (1.2, 0), (1.2, low), (1, low)], fill=tint("accent", 0.75), color=None)
    b.curve([(0, 1), (1, 1), (1, 0)])
    b.curve([(0, low), (1.2, low), (1.2, 0)], color="ink", dash="dashed", width=0.9)
