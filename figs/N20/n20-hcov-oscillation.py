"""N20, Chapter 1, fig:hcov-oscillation. The measures sin(jx) dx on [0, pi] for j = 2 and j = 8.

(a) The densities. (b) The functions nu_j([0, x]) and |nu_j|([0, x]), and the line 2x/pi. The program checks the
formulas for the two functions against sums, and their distance from the limits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi


def nu(j, x):
    return (1 - math.cos(j * x)) / j


def size(j, x):
    k = math.floor(j * x / PI + 1e-12)
    return (2 * k + 1 - math.cos(j * x - k * PI)) / j


N = 40000
for J in (2, 8):
    for X in (0.4, 1.3, 2.2, PI):
        MID = (np.arange(N) + 0.5) * X / N
        assert math.isclose(np.sin(J * MID).sum() * X / N, nu(J, X), abs_tol=1e-6)
        assert math.isclose(np.abs(np.sin(J * MID)).sum() * X / N, size(J, X), abs_tol=1e-6)
    XS = np.linspace(0, PI, 2001)
    assert max(nu(J, x) for x in XS) <= 2 / J + 1e-12
    assert max(abs(size(J, x) - 2 * x / PI) for x in XS) < 1 / J
    assert math.isclose(size(J, PI), 2)

ALT = ("(a) Two waves between -1 and 1 over the interval from 0 to pi, one with a single period and one with four short "
       "periods. Dashed vertical lines mark the middle and the end. (b) Two curves that rise to 2 along a dashed line, one with two wide steps and one with eight small "
       "steps, and two curves near the axis, one with a hump of height 1 and one with four humps of height one quarter.")
TICKS = {"xticks": [PI / 2, PI], "xticklabels": [r"$\frac{\pi}{2}$", r"$\pi$"]}


@figure("n20-hcov-oscillation", size=(FULL * 0.95, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    xs = np.linspace(0, PI, 321)
    colors = {2: "ink", 8: "accent"}
    one.axes(0, PI, -1.1, 1.1, xlabel="", ylabel="", yticks=[-1, 1], xticks=[], zero="", over=0.12)
    for x, name in ((PI / 2, r"\frac{\pi}{2}"), (PI, r"\pi")):
        one.segment((x, -1.1), (x, 1.1), color="muted", width=0.5, dash="dashed")
        one.label((x, -1.1), name, pos="below", gap=3)
    two.axes(0, PI, 0, 2, xlabel="x", ylabel="", yticks=[1, 2], over=0.12, **TICKS)
    for j, color in colors.items():
        one.path([(x, math.sin(j * x)) for x in xs], color=color, width=1.1)
        two.path([(x, nu(j, x)) for x in xs], color=color, width=1.1)
        two.path([(x, size(j, x)) for x in xs], color=color, width=1.1)
    two.segment((0, 0), (PI, 2), color="muted", width=0.8, dash="dashed")
    one.label((PI / 4, 1), "j = 2", pos="above", gap=3)
    one.label((PI * 13 / 16, 1), "j = 8", pos="above", color="accent", gap=3)
    two.label((1.2, size(2, 1.2)), r"\lvert \nu_2 \rvert", pos="above left")
    two.label((2.55, size(8, 2.55)), r"\lvert \nu_8 \rvert", pos="below right", color="accent", gap=4)
    two.label((2.1, nu(2, 2.1)), r"\nu_2", pos="above right")
    two.label((PI * 7 / 8, nu(8, PI * 7 / 8)), r"\nu_8", pos="above", color="accent")
