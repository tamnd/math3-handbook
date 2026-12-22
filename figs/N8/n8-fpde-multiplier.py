"""N8, Chapter 12, fig:fpde-multiplier. The multipliers of heat, the half-plane and waves at 0.1.

e^(-4 pi^2 t xi^2) and cos(2 pi t |xi|) at t = 0.1, and e^(-2 pi y |xi|) at y = 0.1, for |xi| <= 6. The program checks
the values 0.019, 0.533 and 0.809 at xi = 1.
"""

import math

from mhb.figlib import FULL, figure

PI, A = math.pi, 0.1


def heat(x):
    return math.exp(-4 * PI ** 2 * A * x * x)


def plane(x):
    return math.exp(-2 * PI * A * abs(x))


def wave(x):
    return math.cos(2 * PI * A * abs(x))


assert [round(m(1), 3) for m in (heat, plane, wave)] == [0.019, 0.533, 0.809]
assert abs(wave(5) + 1) < 1e-12 and all(m(0) == 1 for m in (heat, plane, wave))

ALT = ("Three even curves of xi from -6 to 6 with the value 1 at 0. The heat multiplier is a narrow bell that is "
       "almost 0 beyond 1. The half-plane multiplier has a corner at 0 and falls more slowly. The wave multiplier is "
       "a cosine that reaches -1 at -5 and 5 and does not decay.")


@figure("n8-fpde-multiplier", size=(FULL * 0.85, 2.1), aspect="auto", alt=ALT)
def multiplier(c):
    c.axes(-6, 6, -1.1, 1.15, xlabel=r"\xi", ylabel="", xticks=[-5, -1, 1, 5], yticks=[-1, 1], over=0.25,
           origin=(-6, 0))
    c.function(wave, -6, 6, n=600, color="series2", width=0.9)
    c.function(plane, -6, 0, n=300, color="series1", width=0.9, dash="dashed")
    c.function(plane, 0, 6, n=300, color="series1", width=0.9, dash="dashed")
    c.function(heat, -6, 6, n=900, color="series3", width=1.0)
    c.label((0.8, 0.12), r"e^{-4\pi^2 t\xi^2}", pos="right", size="scriptsize", color="series3", gap=2)
    c.label((2.6, plane(2.6)), r"e^{-2\pi y|\xi|}", pos="above right", size="scriptsize", color="series1", gap=3)
    c.label((3.6, wave(3.6)), r"\cos(2\pi t|\xi|)", pos="left", size="scriptsize", color="series2", gap=6)
