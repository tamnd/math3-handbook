"""N11, Chapter 1, fig:esb-opening. The functions sqrt(x^2 + 1/k^2), their slopes and their energies.

The energy of u_k on (-1, 1) is 2 - (2/k) atan k. The program checks this by Simpson's rule, and that it increases to 2.
"""

import math

from mhb.figlib import FULL, figure


def u(k, x):
    return math.sqrt(x * x + 1 / (k * k))


def du(k, x):
    return x / u(k, x)


def energy(k):
    return 2 - 2 / k * math.atan(k)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


for k in range(1, 17):
    assert abs(simpson(lambda x: du(k, x) ** 2, -1, 1) - energy(k)) < 1e-6
    assert energy(k) < energy(k + 1) < 2

KS = [(2, "muted"), (4, "muted"), (8, "accent")]
ALT = ("Three panels. (a) Three rounded valleys over the interval from -1 to 1, one below the other, and below them the "
       "graph of the absolute value with a sharp corner at 0. (b) Three rising curves from near -1 to near 1. They are "
       "steeper and steeper at 0 and approach a step from -1 to 1. (c) Sixteen dots that rise from 0.43 toward a dashed "
       "line at the height 2.")


@figure("n11-esb-opening", size=(FULL * 0.95, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def draw(one, two, three):
    xs = [i / 100 - 1 for i in range(201)]
    one.axes(-1.1, 1.1, 0, 1.2, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1], over=0.1)
    for k, col in KS:
        one.path([(x, u(k, x)) for x in xs], color=col, width=0.9)
    one.path([(-1, 1), (0, 0), (1, 1)], color="ink", width=1.4)
    one.label((0.22, u(2, 0.22)), "u_2", pos="above", size="scriptsize", gap=2)
    one.label((-0.62, 0.55), "|x|", pos="below left", size="scriptsize", gap=2)
    two.axes(-1.1, 1.1, -1.15, 1.2, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1], over=0.3, zero="")
    two.label((0, 0), "0", pos="below right", size="footnotesize")
    two.label((0, -1), "-1", pos="right", size="footnotesize", gap=4)
    for k, col in KS:
        two.path([(x, du(k, x)) for x in xs], color=col, width=0.9)
    two.segment((-1, -1), (0, -1), color="ink", width=1.4)
    two.segment((0, 1), (1, 1), color="ink", width=1.4)
    two.label((0.42, du(2, 0.42)), "u_2'", pos="below right", size="scriptsize", gap=2)
    three.axes(0, 17, 0, 2.3, xlabel="k", ylabel="", xticks=[4, 8, 12, 16], yticks=[1, 2], over=0.1)
    three.segment((0, 2), (17, 2), color="ink", width=0.6, dash="dashed")
    for k in range(1, 17):
        three.point((k, energy(k)), color="accent", r=1.4)
