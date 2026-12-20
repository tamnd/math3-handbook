"""P1, Chapter 4, fig:exp-chebyshev-bound. Chebyshev's inequality against the exact tails.

Panel (a): the standard normal density, with the two tails beyond -k sigma and k sigma shaded for k = 1.5. Panel (b):
P(|X - mu| >= k sigma) as a function of k for the normal law, 2 (1 - Phi(k)) = erfc(k / sqrt 2), and for the uniform
law, max(0, 1 - k / sqrt 3), with the bound 1/k^2. The program checks on a grid that the bound lies above both.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style


def normal_tail(k):
    return math.erfc(k / math.sqrt(2))


def uniform_tail(k):
    return max(0.0, 1 - k / math.sqrt(3))


K = np.linspace(1, 4, 301)
assert all(1 / k ** 2 >= max(normal_tail(k), uniform_tail(k)) for k in K)
assert abs(normal_tail(1.5) - 0.1336) < 1e-4 and abs(1 / 1.5 ** 2 - 0.4444) < 1e-4


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


ALT = ("Two panels. (a) The standard normal bell curve with the two tails beyond minus 1.5 and plus 1.5 shaded. "
       "(b) Three curves against k from 0 to 4: the bound 1 over k squared on top, the normal tail below it, and the "
       "uniform tail, a dashed line that reaches 0 at the square root of 3.")


@figure("p1-chebyshev-bound", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def chebyshev(a, b):
    k = 1.5
    for s in (-1, 1):
        xs = np.linspace(k, 3.6, 50) * s
        a.region([(s * k, 0)] + [(x, phi(x)) for x in xs] + [(s * 3.6, 0)], k=0.65)
    a.axes(-3.6, 3.6, 0, 0.45, xlabel="x", ylabel="", xticks=[-1.5, 1.5], yticks=(), origin=(0, 0),
           xticklabels=[r"-k\sigma", r"k\sigma"])
    a.function(phi, -3.6, 3.6, color="accent", width=style.CURVE)
    a.caption = r"the tails for $k = 1.5$"
    b.axes(0, 4, 0, 1.15, xlabel="k", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1])
    b.function(lambda x: 1 / x ** 2, 0.93, 4, color="muted", width=style.VECTOR)
    b.function(uniform_tail, 0, 4, n=401, color="accent", width=style.VECTOR, dash="dashed")
    b.function(normal_tail, 0, 4, color="accent", width=style.CURVE)
    b.label((2.2, 1 / 2.2 ** 2), r"\tfrac{1}{k^2}", pos="above right", size="footnotesize", color="muted")
    b.label((1.0, normal_tail(1.0)), r"\text{normal}", pos="below left", size="scriptsize")
    b.label((1.2, uniform_tail(1.2)), r"\text{uniform}", pos="above right", size="scriptsize", halo=True)
    b.caption = r"$\mathbb{P}(|X - \mu| \ge k\sigma)$"
