"""N13, Chapter 6, fig:hml-chirp. A Gaussian and its image under the multiplier e^{i xi^2}.

f = e^{-pi a x^2} with a = pi c, and |Tf| = (1 + c^2)^{-1/4} e^{-pi a x^2/(1 + c^2)}. The program checks the formula for
Tf by the inversion integral, and the ratios of the norms in L^4: 0.917, 0.750 and 0.562 for c = 1, 3 and 10.
"""

import cmath
import math

from mhb.figlib import FULL, figure

B = 1.6


def f(x, c):
    return math.exp(-math.pi ** 2 * c * x * x)


def image(x, c):
    return (1 + c * c) ** -0.25 * math.exp(-math.pi ** 2 * c * x * x / (1 + c * c))


def inversion(x, c, h=0.01):
    """The integral of f^(xi) e^{i xi^2} e^{2 pi i x xi}, with f^(xi) = a^{-1/2} e^{-pi xi^2/a}."""
    a = math.pi * c
    return h * sum(a ** -0.5 * cmath.exp(-math.pi * (k * h) ** 2 / a + 1j * (k * h) ** 2 + 2j * math.pi * x * k * h)
                   for k in range(-2500, 2501))


def norm4(g, c, h=0.002):
    return (h * sum(g(k * h, c) ** 4 for k in range(-3000, 3001))) ** 0.25


RATIO = {1: 0.917, 3: 0.750, 10: 0.562}
for c, r in RATIO.items():
    for x in (0, 0.2, 0.7):
        assert abs(abs(inversion(x, c)) - image(x, c)) < 1e-8
    q = norm4(image, c) / norm4(f, c)
    assert abs(q - (1 + c * c) ** -0.125) < 1e-9 and round(q, 3) == r

ALT = ("Three panels with two bell curves each. The solid curve has height 1 and becomes narrower from left to right. The "
       "dashed curve is lower and wider, and the difference grows from left to right.")


@figure("n13-hml-chirp", size=(FULL * 0.95, 1.7), panels=3, share=True, aspect="auto", alt=ALT)
def chirp(p, q, r):
    for d, c in ((p, 1), (q, 3), (r, 10)):
        d.axes(-B, B, 0, 1.1, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1], over=0.12, zero="", bare=("y1",))
        d.function(lambda x: f(x, c), -B, B, n=400, color="series1", width=1.2)
        d.function(lambda x: image(x, c), -B, B, n=300, color="series2", width=1.2, dash="dashed")
        d.caption = rf"$c = {c}$"
