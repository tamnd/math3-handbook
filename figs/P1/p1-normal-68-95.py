"""P1, Chapter 6, fig:cl-normal-68-95. The areas under the normal density within 1, 2 and 3 standard deviations.

Three panels, each the density of N(mu, sigma^2) on the scale x = mu + z sigma, with the area over [mu - k sigma,
mu + k sigma] shaded for k = 1, 2 and 3. The areas are 2 Phi(k) - 1 = erf(k / sqrt 2): 0.6827, 0.9545 and 0.9973. The
program computes them with math.erf and checks them against Simpson's rule.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style


def phi(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if j % 2 else 2) * f(a + j * h) for j in range(1, n)))


AREA = {k: math.erf(k / math.sqrt(2)) for k in (1, 2, 3)}
for k, v in AREA.items():
    assert abs(simpson(phi, -k, k) - v) < 1e-12
assert [round(AREA[k], 4) for k in (1, 2, 3)] == [0.6827, 0.9545, 0.9973]

ALT = ("Three bells. In the first the middle part between minus one and one standard deviation is shaded, with the "
       "area 0.683. In the second the part within two standard deviations is shaded, with 0.954. In the third "
       "nearly the whole bell is shaded, within three standard deviations, with 0.997.")

TICKS = [-3, -2, -1, 0, 1, 2, 3]
LABELS = [r"\mu{-}3\sigma", "", r"\mu{-}\sigma", r"\mu", r"\mu{+}\sigma", "", r"\mu{+}3\sigma"]


@figure("p1-normal-68-95", size=(FULL, 1.75), panels=3, share=True, aspect="auto", alt=ALT)
def rule(a, b, c):
    for cv, k in ((a, 1), (b, 2), (c, 3)):
        zs = np.linspace(-k, k, 120)
        cv.region([(-k, 0)] + [(z, phi(z)) for z in zs] + [(k, 0)], k=0.55)
        cv.function(phi, -3.8, 3.8, color="accent", width=style.CURVE)
        cv.label((0, 0.15), f"{AREA[k]:.3f}", pos="center", size="footnotesize")
        cv.axes(-3.8, 3.8, 0, 0.45, xlabel="", ylabel="", xticks=TICKS, xticklabels=LABELS, yticks=(),
                origin=(-3.8, 0), zero="")
        cv.caption = rf"within ${k}\sigma$ of $\mu$" if k > 1 else r"within $\sigma$ of $\mu$"
