"""P7, Chapter 10, fig:cgla-contiguity. Three pairs of densities: N(0, 1) and N(1, 1); N(0, 1) and N(1, 1/25); and the laws of
n (max - 1) for n = 25 values that are uniform on (0, 1) and on (0, 1 + 1/n), with the mass outside the first law tinted.
"""

from statistics import NormalDist

from mhb.figlib import FULL, figure, tint

N = 25
P, Q1, Q2 = NormalDist(0, 1), NormalDist(1, 1), NormalDist(1, 1 / N ** 0.5)


def top(x, h):
    """The density of n (max - 1) at x for n values uniform on (0, 1 + h/n)."""
    return (1 + x / N) ** (N - 1) / (1 + h / N) ** N


STEP = 0.01
new = sum(top((i + 0.5) * STEP, 1) for i in range(100)) * STEP
assert abs(new - (1 - (1 + 1 / N) ** -N)) < 1e-4 and abs(new - 0.625) < 5e-4
assert abs(top(0, 0) - 1) < 1e-12 and top(1, 1) < 1 and Q2.pdf(1) < 2

ALT = ("(a) Two bell curves of the same width with the centers 0 and 1. (b) A wide bell curve with the center 0 and a narrow, high "
       "one with the center 1. (c) Two rising curves. The solid one ends at 0 with the height 1. The dashed one ends at 1, and the "
       "area under it from 0 to 1 is tinted.")


@figure("p7-cgla-contiguity", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def contiguity(a, b, c):
    xs = [-3.2 + 0.05 * i for i in range(149)]
    a.axes(-3.2, 4.2, 0, 0.42, xlabel="x", ylabel="", xticks=[-2, 0, 1, 3], yticks=(), over=0.03, zero="")
    a.curve([(x, P.pdf(x)) for x in xs])
    a.curve([(x, Q1.pdf(x)) for x in xs], color="ink", dash="dashed")
    fine = [-0.2 + 0.02 * i for i in range(121)]
    b.axes(-3.2, 4.2, 0, 2.05, xlabel="x", ylabel="", xticks=[-2, 0, 1, 3], yticks=(), over=0.15, zero="")
    b.curve([(x, P.pdf(x)) for x in xs])
    b.curve([(x, Q2.pdf(x)) for x in fine], color="ink", dash="dashed")
    low = [-5 + 0.1 * i for i in range(51)]
    more = [0.05 * i for i in range(21)]
    c.axes(-5, 1.6, 0, 1.05, xlabel="x", ylabel="", xticks=[-4, -2, 0, 1], yticks=(), over=0.08, zero="")
    c.polygon([(0, 0)] + [(x, top(x, 1)) for x in more] + [(1, 0)], fill=tint("accent", 0.75), color=None)
    c.curve([(x, top(x, 0)) for x in low])
    c.segment((0, 1), (0, 0), color="accent", width=1.3)
    c.curve([(x, top(x, 1)) for x in low + more[1:]], color="ink", dash="dashed")
    c.segment((1, 0), (1, top(1, 1)), color="ink", width=1.3, dash="dashed")
