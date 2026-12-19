"""N6, Chapter 12, fig:rmk-opening. Tent functions that shrink to the interval [1, 2], and the values of a positive
functional on them.

The functional is Lambda f = int_0^3 f(x) dx + f(2)/2: Lebesgue measure on [0, 3] plus a point mass 1/2 at x = 2. The
outer tent of width h is 1 on [1, 2], 0 outside (1 - h, 2 + h) and linear between; the inner tent of width h is 0
outside [1 + h, 2 - h], 1 on [1 + 2h, 2 - 2h] and linear between. Left: the outer tents for h = 1/2, 1/4, 1/8 (solid)
and the inner tents for h = 1/8, 1/16 (dashed), with the point mass drawn as a stem of height 1/2 at x = 2. Right:
Lambda of the outer tent, 3/2 + h, and of the inner tent, 1 - 3h, for h = 2^(-k), k = 2, ..., 10, with the limits
mu([1, 2]) = 3/2 and mu((1, 2)) = 1 as dotted lines.

The program computes the integrals by the two-point Gauss rule on cells of width 2^(-12), whose edges hold every
kink, and checks both formulas to 1e-12, that the outer values decrease and that the inner values increase.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A, B = 1.0, 2.0


def outer(h):
    return lambda x: np.clip(np.minimum((x - A) / h + 1, (B - x) / h + 1), 0, 1)


def inner(h):
    return lambda x: np.clip(np.minimum((x - A) / h - 1, (B - x) / h - 1), 0, 1)


N = 3 * 2 ** 12
STEP = 3 / N
MID = (np.arange(N) + 0.5) * STEP
G = STEP / (2 * math.sqrt(3))
NODES = np.concatenate([MID - G, MID + G])


def lam(f):
    return float(f(NODES).sum() * STEP / 2 + 0.5 * f(np.array([2.0]))[0])


KS = list(range(2, 11))
UP = [lam(outer(2.0 ** -k)) for k in KS]
LO = [lam(inner(2.0 ** -k)) for k in KS]
for k, u, lo in zip(KS, UP, LO):
    assert abs(u - (1.5 + 2.0 ** -k)) < 1e-12 and abs(lo - (1 - 3 * 2.0 ** -k)) < 1e-12
assert all(x > y for x, y in zip(UP, UP[1:])) and all(x < y for x, y in zip(LO, LO[1:]))

ALT = ("Two panels. Left: on the interval from 0 to 3, three solid tent shapes that equal 1 on the interval from 1 to"
       " 2 and narrow towards it, and two dashed tent shapes inside it. A stem of height one half stands at 2. "
       "Right: the values of the functional on the solid tents fall towards 3/2, and on the dashed tents they rise "
       "towards 1.")


@figure("n6-rmk-opening", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(0, 3, 0, 1, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"],
           over=0.15)
    xs = np.linspace(0, 3, 601)
    for h in (0.5, 0.25, 0.125):
        a.path(list(zip(xs, outer(h)(xs))), color="series1", width=0.8)
    for h in (0.125, 0.0625):
        a.path(list(zip(xs, inner(h)(xs))), color="series2", width=0.8, dash="dashed")
    a.segment((2, 0), (2, 0.5), color="ink", width=1.4)
    a.point((2, 0.5), color="ink", r=1.8)
    a.caption = r"tents $T_h \ge \mathbf{1}_{[1, 2]}$ and $t_h \le \mathbf{1}_{(1, 2)}$"
    b.axes(2, 10, 0.2, 1.8, xlabel="k", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.5, 1, 1.5],
           yticklabels=[r"\tfrac12", "1", r"\tfrac32"], origin=(2, 0.2), over=0.4, zero="")
    b.segment((2, 1.5), (10, 1.5), color="muted", width=0.5, dash="dotted")
    b.segment((2, 1.0), (10, 1.0), color="muted", width=0.5, dash="dotted")
    for k, u, lo in zip(KS, UP, LO):
        b.point((k, u), color="series1", r=1.6)
        b.point((k, lo), color="series2", r=1.6)
    b.label((10, 1.5), r"\Lambda T_h", pos="above left", size="footnotesize")
    b.label((10, 1.0), r"\Lambda t_h", pos="below left", size="footnotesize")
    b.caption = r"values for $h = 2^{-k}$"
