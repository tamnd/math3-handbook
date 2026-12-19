"""P3, Chapter 6, fig:chf-tail-bound. The area under 1 - phi near 0 controls the tails.

Panel (a) draws 1 - phi(t) on [-3, 3] for the standard Cauchy law, phi(t) = exp(-|t|), and shades the area over
[-u, u] for u = 1. Divided by u, this area is 2 - 2 (1 - exp(-u)) / u, and it bounds P(|X| > 2/u). Panel (b) draws,
against u in (0, 2], the Cauchy tail P(|X| > 2/u) = 1 - (2/pi) arctan(2/u) (solid) and the bound (dashed). The
program checks that the bound holds at 200 points and that the bound at u = 1 is 2 / e = 0.7358.
"""

import math

from mhb.figlib import FULL, figure


def bound(u):
    return 2 - 2 * (1 - math.exp(-u)) / u


def tail(u):
    return 1 - 2 / math.pi * math.atan(2 / u)


assert all(tail(2 * j / 200) <= bound(2 * j / 200) for j in range(1, 201))
assert abs(bound(1) - 2 / math.e) < 1e-12

ALT = ("Two panels. (a) A V-shaped curve 1 - exp(-|t|) with its bottom 0 at t = 0, rising toward 1 on both sides; "
       "the area under it between -1 and 1 is shaded. (b) For u from 0 to 2, a solid tail curve that rises from 0 "
       "to 0.5 and a dashed bound above it that rises from 0 to about 1.14.")


@figure("p3-chf-tail-bound", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def tailbound(a, b):
    a.axes(-3, 3, 0, 1.05, xlabel="t", ylabel="", xticks=[-2, -1, 1, 2], yticks=[0.5, 1], origin=(0, 0), over=0.4)
    pts = [(-1 + j / 50, 1 - math.exp(-abs(-1 + j / 50))) for j in range(101)]
    a.region([(-1, 0)] + pts + [(1, 0)], color="series2")
    a.function(lambda t: 1 - math.exp(-abs(t)), -3, 3, n=301, color="series1", width=0.9)
    a.label((-1, 0), r"-u", pos="below", size="footnotesize")
    a.label((1, 0), r"u", pos="below", size="footnotesize")
    a.caption = r"$1 - e^{-\lvert t \rvert}$, area over $[-u, u]$"
    b.axes(0, 2, 0, 1.2, xlabel="u", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.5, 1], origin=(0, 0), over=0.15)
    b.function(lambda u: bound(u) if u > 0 else 0.0, 0, 2, n=201, color="series2", width=0.8, dash="dashed")
    b.function(lambda u: tail(u) if u > 0 else 0.0, 0, 2, n=201, color="series1", width=0.9)
    b.label((1.25, 0.88), r"\textstyle \frac1u \int_{-u}^{u} (1 - \varphi)", pos="left", size="footnotesize",
            color="series2")
    b.label((1.4, 0.37), r"\mathbb{P}(\lvert X \rvert > 2/u)", pos="below", size="footnotesize", color="series1")
    b.caption = "the tail and its bound"
