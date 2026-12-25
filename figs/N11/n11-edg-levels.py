"""N11, Chapter 9, fig:edg-levels. A function on an interval, the radii r_j and the heights k_j of the iteration."""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def u(x):
    return 0.55 + 0.28 * math.cos(7 * x + 0.5) + 0.5 * x * x


def r(j):
    return 0.5 + 2.0 ** (-j - 1)


def k(j):
    return 1 - 2.0 ** -j


assert r(0) == 1 and r(1) == 0.75 and k(1) == 0.5
assert max(u(i / 1000) for i in range(-500, 501)) < k(3) and u(0.98) > 1

ALT = ("The graph of a function with one hill in the middle and high values at both ends. Horizontal segments at the "
       "heights 0, k/2, 3k/4 and 7k/8, each one shorter than the one below. The parts of the region below the graph "
       "and above the second segment are shaded. A dashed line at the height k is above the hill.")


@figure("n11-edg-levels", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.view(-1.12, 1.24, -0.14, 1.32)
    run = []
    for i in range(301):
        x = -0.75 + 1.5 * i / 300
        if u(x) > 0.5:
            run.append((x, u(x)))
        if run and (u(x) <= 0.5 or i == 300):
            c.polygon([(run[0][0], 0.5)] + run + [(run[-1][0], 0.5)], fill=tint("ink", 0.8), color=None, layer=0)
            run = []
    c.segment((-0.5, 1), (0.5, 1), color="muted", width=0.8, dash="dashed")
    c.label((0.5, 1), "k", pos="right", size="footnotesize")
    c.path([(-1 + 2 * i / 200, u(-1 + 2 * i / 200)) for i in range(201)], color="accent", width=1.4)
    for j in range(4):
        c.segment((-r(j), k(j)), (r(j), k(j)), color="ink", width=1)
        for s in (-1, 1):
            c.segment((s * r(j), k(j) - 0.025), (s * r(j), k(j) + 0.025), color="ink", width=1)
    for j in range(3):
        c.label((r(j), k(j)), f"k_{j}", pos="right", size="footnotesize")
        c.segment((-r(j), k(j)), (-r(j), 0), color="muted", width=0.5, dash="dotted")
        c.label((-r(j), 0), f"-r_{j}", pos="below", size="footnotesize")
    c.label((0, 0), "0", pos="below", size="footnotesize")
    c.label((0.9, u(0.9)), "u", pos="above left")
