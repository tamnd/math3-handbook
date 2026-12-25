"""N11, Chapter 6, fig:esc-exponent. Measured Hölder exponents of second derivatives.

(a) For u = r^(2+g) sin 2t/(g(4+g)), with Laplacian r^g sin 2t, the exponent of the mixed derivative against g, from
the oscillation integrals over the discs of radius 2^-6 and 2^-7. The slope 1 is asserted.
(b) For u = xy sqrt(-log r) the same exponent at the radii 2^-k. The numbers are the output of the tests in
examples/N11/schauder, and the program checks two of them.
"""

import math

from mhb.figlib import FULL, figure


def oscillation(g, r, m=24):
    area = total = square = 0.0
    for i in range(m):
        s = (i + 0.5) * r / m
        for k in range(4 * m):
            t = (k + 0.5) * math.pi / (2 * m)
            v = g(s * math.cos(t), s * math.sin(t))
            area, total, square = area + s, total + s * v, square + s * v * v
    return math.sqrt(square / area - (total / area) ** 2)


def exponent(u, k):
    def mixed(x, y):
        h = math.hypot(x, y) / 1000
        return (u(x + h, y + h) - u(x + h, y - h) - u(x - h, y + h) + u(x - h, y - h)) / (4 * h * h)
    return math.log2(oscillation(mixed, 2.0 ** -k) / oscillation(mixed, 2.0 ** -k / 2))


def power(g):
    return lambda x, y: 2 * x * y * math.hypot(x, y) ** g / (g * (4 + g))


GAMMAS = [i / 10 for i in range(1, 10)]
MEASURED = [exponent(power(g), 6) for g in GAMMAS]
MEAN = sum(GAMMAS) / 9
SLOPE = sum((g - MEAN) * e for g, e in zip(GAMMAS, MEASURED)) / sum((g - MEAN) ** 2 for g in GAMMAS)
assert abs(SLOPE - 1) < 0.005 and all(abs(g - e) < 0.005 for g, e in zip(GAMMAS, MEASURED))

LOGS = {3: 0.1906, 6: 0.1052, 12: 0.0559, 24: 0.0289, 48: 0.0147}
for K in (6, 24):
    assert abs(exponent(lambda x, y: x * y * math.sqrt(-math.log(math.hypot(x, y))), K) - LOGS[K]) < 2e-3

ALT = ("(a) Nine dots for the exponents 0.1 to 0.9 lie on the diagonal of the square. (b) Five dots over k = 3, 6, "
       "12, 24, 48 with the heights 0.19, 0.11, 0.06, 0.03 and 0.01 fall toward the axis.")


@figure("n11-esc-exponent", size=(FULL * 0.9, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 1, xlabel=r"\gamma", ylabel="", xticks=[0, 0.5, 1], yticks=[0.5, 1], over=0.06)
    one.segment((0, 0), (1, 1), color="muted", width=0.8, dash="dashed")
    for g, e in zip(GAMMAS, MEASURED):
        one.point((g, e), color="accent", r=2)
    two.axes(0, 50, 0, 0.2, xlabel="k", ylabel="", xticks=[0, 12, 24, 48], yticks=[0.1, 0.2], over=0.012)
    for k, e in LOGS.items():
        two.point((k, e), color="accent", r=2)
