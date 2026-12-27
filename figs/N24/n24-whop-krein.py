"""N24, Chapter 9, fig:whop-krein. Null functions and conditions of W for the symbol t^kappa, kappa = -2, ..., 2.

For t = (w - i)/(w + i) and kappa < 0 the null space has the basis exp(-x), x exp(-x), ... with |kappa| functions. For kappa > 0
the conditions have the same functions w_j. The program checks both for |kappa| = 1 and 2 with transforms: the transform of a
null function h, times t^kappa, has all its poles in the upper half-plane, and so it has no part on x > 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

X = np.linspace(0, 60, 600001)
W = np.array([-2.0, 0.3, 1.5])
T = (W - 1j) / (W + 1j)
E0 = np.array([np.trapezoid(np.exp(-X + 1j * w * X), X) for w in W])
E1 = np.array([np.trapezoid(X * np.exp(-X + 1j * w * X), X) for w in W])
assert np.allclose(E0, 1j / (W + 1j), atol=1e-5) and np.allclose(E1, -1 / (W + 1j) ** 2, atol=1e-5)
assert np.allclose(E0 / T, 1j / (W - 1j), atol=1e-5)                          # kappa = -1: a pole at i only
assert np.allclose(E0 / T ** 2, 1j * (W + 1j) / (W - 1j) ** 2, atol=1e-5)     # kappa = -2: a pole at i only
assert np.allclose(E1 / T ** 2, -1 / (W - 1j) ** 2, atol=1e-5)

ALT = ("Five small panels for kappa = minus 2, minus 1, 0, 1, 2. The first has the curves e to the minus x and x times e to the "
       "minus x with the words null space, the second has e to the minus x. The panel for 0 has the word bijective and no "
       "curve. The fourth has e to the minus x with the word conditions, and the fifth has both curves.")


@figure("n24-whop-krein", size=(FULL * 0.95, 1.5), panels=5, aspect="auto", alt=ALT)
def krein(*panels):
    xs = np.linspace(0, 4.6, 93)
    for kappa, c in zip(range(-2, 3), panels):
        c.view(-0.35, 5.2, -0.3, 1.45)
        c.arrow((0, 0), (5.1, 0), color="ink", width=0.6)
        c.arrow((0, 0), (0, 1.2), color="ink", width=0.6)
        color = "series1" if kappa < 0 else "series2"
        if kappa:
            c.curve([(x, float(np.exp(-x))) for x in xs], color=color, width=1.2)
            c.label((0.75, 0.62), "e^{-x}", pos="right", size="scriptsize", color=color, gap=0)
        if abs(kappa) == 2:
            c.curve([(x, float(x * np.exp(-x))) for x in xs], color=color, width=1.2, dash="dashed")
            c.label((2.1, 0.36), "x e^{-x}", pos="right", size="scriptsize", color=color, gap=0)
        words = "null space" if kappa < 0 else "conditions" if kappa else "bijective"
        if kappa:
            c.text((2.6, 1.3), words, pos="center", size="scriptsize", color=color)
        else:
            c.text((2.6, 0.55), words, pos="center", size="scriptsize")
        c.caption = rf"$\kappa = {kappa}$"
