"""T3, Chapter 6, fig:anzr-opening. The first 100 zeros of zeta in the plane of 1 - sigma (logarithmic scale) and t, the
region of Kadiri and the region of thm:anzr-zeta.

The program counts the zeros up to t = 237 and checks the two widths at the hundredth zero that the text quotes."""

from math import log, log10

from _anzf import zeros
from _anzr import KADIRI
from mhb.figlib import FULL, figure

G = list(zeros(1, 237))
assert len(G) == 100 and abs(G[0] - 14.134725) < 1e-6 and abs(G[-1] - 236.5242) < 5e-5
T, END = 240, 5.4


def u(width):
    return -log10(width)


assert abs(KADIRI / log(G[-1]) - 0.0321) < 5e-5 and abs(1 / (4100 * log(G[-1] + 2)) - 4.46e-5) < 5e-8
TS = [2 + 0.5 * k for k in range(2 * T - 3)]
SOLID = [(u(KADIRI / log(t)), t) for t in TS]
DASHED = [(u(1 / (4100 * log(t + 2))), t) for t in [0.5 * k for k in range(2 * T + 1)]]
assert all(x > u(0.5) for x, t in SOLID) and all(x < END for x, t in DASHED)
ALT = ("The horizontal axis shows 1 minus sigma on a logarithmic scale, from 1 on the left to a little less than 0.00001 "
       "on the right. The vertical axis shows t from 0 to 240. A hundred dots stand on the vertical line 1 - sigma = "
       "one half, the lowest at 14.1 and the highest at 236.5. A solid curve starts near the bottom at 0.25 and moves to "
       "the right, to 0.032 at the top. Everything on its right side is shaded. A dashed curve inside the shaded part "
       "goes from 0.00035 at the bottom to 0.000044 at the top.")


@figure("t3-anzr-opening", size=(FULL * 0.95, 2.7), aspect="auto", alt=ALT)
def opening(c):
    c.region(SOLID + [(END, T), (END, 2)], k=0.85)
    c.axes(0, END, 0, T, xlabel=r"1 - \sigma", ylabel="t", xticks=[u(0.5), 1, 2, 3, 4, 5],
           xticklabels=[r"\frac{1}{2}", r"10^{-1}", r"10^{-2}", r"10^{-3}", r"10^{-4}", r"10^{-5}"],
           yticks=[50, 100, 150, 200], over=0.12, zero="1")
    c.construction((u(0.5), 0), (u(0.5), T))
    for g in G:
        c.point((u(0.5), g), color="ink", r=0.9)
    c.curve(SOLID, color="accent", width=1.3)
    c.curve(DASHED, color="accent", width=1.1, dash="dashed")
