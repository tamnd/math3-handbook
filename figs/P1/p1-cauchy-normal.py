"""P1, Chapter 6, fig:cl-cauchy-normal. The standard Cauchy and standard normal densities, and their tails.

Panel (a): the densities 1 / (pi (1 + x^2)) and e^{-x^2/2} / sqrt(2 pi) on [-5, 5]. Panel (b): the tails P(|X| > x)
on a logarithmic scale for x in [0, 6]: 1 - (2/pi) arctan x for the Cauchy law and erfc(x / sqrt 2) for the normal
law. The program checks the values at x = 3 and x = 6 and plots log10 of the tails.
"""

import math

from mhb.figlib import FULL, figure, style


def normal(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def cauchy(x):
    return 1 / (math.pi * (1 + x * x))


def tail_c(x):
    return 1 - 2 / math.pi * math.atan(x)


def tail_n(x):
    return math.erfc(x / math.sqrt(2))


assert abs(tail_c(3) - 0.2048) < 1e-4 and abs(tail_n(3) - 0.0027) < 1e-4
assert abs(tail_c(6) - 0.1051) < 1e-4 and 1.9e-9 < tail_n(6) < 2.0e-9

ALT = ("Two panels. (a) A normal bell and a Cauchy bell; the Cauchy bell is lower in the middle and higher far out. "
       "(b) Two tail curves on a logarithmic scale: the Cauchy tail decreases slowly to about 0.1 at 6, while the "
       "normal tail falls to about two in a billion.")


@figure("p1-cauchy-normal", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def cauchy_normal(a, b):
    a.function(normal, -5, 5, color="muted", width=style.VECTOR, dash="dashed")
    a.function(cauchy, -5, 5, color="accent", width=style.CURVE)
    a.label((1.2, normal(1.2)), r"\text{normal}", pos="above right", size="scriptsize")
    a.label((3.2, cauchy(3.2)), r"\text{Cauchy}", pos="above", size="scriptsize")
    a.axes(-5, 5, 0, 0.45, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.1, 0.2, 0.3, 0.4], zero="", halo=True)
    a.caption = "the densities"
    b.function(lambda x: math.log10(tail_n(x)), 0, 6, color="muted", width=style.VECTOR, dash="dashed")
    b.function(lambda x: math.log10(tail_c(x)), 0, 6, color="accent", width=style.CURVE)
    b.label((3.3, math.log10(tail_n(3.3))), r"\text{normal}", pos="left", size="scriptsize")
    b.label((4.5, math.log10(tail_c(4.5))), r"\text{Cauchy}", pos="above", size="scriptsize")
    b.axes(0, 6, -9, 0, xlabel="x", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-9, -6, -3, 0],
           yticklabels=[r"10^{-9}", r"10^{-6}", r"10^{-3}", "1"], origin=(0, -9), zero="", halo=True)
    b.caption = r"$\mathbb{P}(\lvert X \rvert > x)$, log scale"
