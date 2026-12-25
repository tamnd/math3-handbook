"""C6, Chapter 9, fig:sprs-jump. The step 1 on [0, 1/3), 0 on [1/3, 1), with 8 Haar terms and with 17 Fourier terms.

Haar: the constant 1/3 and one coefficient of square 2^(-j)/9 on each level j = 0, ..., 6, so the approximation is f
outside the dyadic interval of length 2^(-7) that holds 1/3, and the squared error is 2^(-6)/9 = 0.0017361.
Fourier: c_n = (1 - e^(-2 pi i n/3))/(2 pi i n) for |n| <= 8, and the squared error is 1/3 - sum |c_n|^2 = 0.0111905.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def psi(j, l, t):
    s = 2 ** j * t - l
    return 0.0 if not 0 <= s < 1 else 2 ** (j / 2) * (1 if s < 0.5 else -1)


def haar_coefficient(j, l):
    """The integral of psi_{j,l} over [0, 1/3)."""
    a, m, b = l / 2 ** j, (l + 0.5) / 2 ** j, (l + 1) / 2 ** j
    up = max(0, min(m, 1 / 3) - a)
    down = max(0, min(b, 1 / 3) - m)
    return 2 ** (j / 2) * (up - down)


HAAR = [(j, l, haar_coefficient(j, l)) for j in range(7) for l in range(2 ** j)]
HAAR = [h for h in HAAR if abs(h[2]) > 1e-12]
assert len(HAAR) == 7 and all(abs(c * c - 2.0 ** -j / 9) < 1e-12 for j, l, c in HAAR)
ERR_H = 1 / 3 - 1 / 9 - sum(c * c for j, l, c in HAAR)
C = {n: (1 - cmath.exp(-2j * math.pi * n / 3)) / (2j * math.pi * n) if n else 1 / 3 for n in range(-8, 9)}
ERR_F = 1 / 3 - sum(abs(c) ** 2 for c in C.values())
assert round(ERR_H, 7) == 0.0017361 and round(ERR_F, 7) == 0.0111905


def fourier(t):
    return sum(c * cmath.exp(2j * math.pi * n * t) for n, c in C.items()).real


ALT = ("Two panels with the step from 1 to 0 at 1/3. Left: with 8 Haar terms the approximation agrees with the step, "
       "but for one interval of length 1/128 around 1/3. Right: with 17 Fourier terms it swings around the step "
       "on the whole interval, most of all near 0, 1/3 and 1.")


@figure("c6-sprs-jump", size=(FULL * 0.95, 1.9), panels=2, share=True, aspect="auto", alt=ALT)
def jump(left, right):
    for a in (left, right):
        a.axes(0, 1, 0, 1.15, xlabel="t", ylabel="", xticks=[1 / 3, 1], xticklabels=["1/3", "1"], yticks=[1],
               over=0.06)
    a, b = 42 / 128, 43 / 128
    mean = (1 / 3 - a) * 128
    left.curve([(0, 1), (a, 1), (a, mean), (b, mean), (b, 0), (1, 0)], color="accent")
    right.polyline([(0, 1), (1 / 3, 1), (1 / 3, 0), (1, 0)], color="muted", width=0.6)
    right.function(fourier, 0, 1, n=500, color="accent", width=1.0)
    left.text((0.7, 0.75), "8 Haar terms", size="scriptsize")
    right.text((0.7, 0.75), "17 Fourier terms", size="scriptsize")
