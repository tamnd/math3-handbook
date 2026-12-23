"""N16, Chapter 6, fig:gkm-kuzmin. The error of the law of G^n x on a logarithmic scale.

The law F_{n+1}(t) = sum over k of F_n(1/k) - F_n(1/(k+t)) is iterated from F_0(t) = t on 201 points with cubic
interpolation, 200 terms and a midpoint tail. The program asserts the errors 0.0861, 0.0305, 0.0087, 0.0027, 0.0008,
0.0002 of the text, that the quotient of the last two errors is within 0.01 of Wirsing's constant 0.30366, and that
all errors are below theta^n log 2 with theta = 2 zeta(3) - zeta(2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, TERMS, STEPS = 200, 200, 8
WIRSING = 0.3036630029
THETA = 2 * sum(k ** -3.0 for k in range(1, 100001)) - math.pi ** 2 / 6
assert abs(THETA - 0.7592) < 5e-5


def at(f, x):
    """Cubic interpolation of the grid values f at the points x."""
    s = np.asarray(x, dtype=float) * M
    i = np.clip(np.floor(s).astype(int) - 1, 0, M - 3)
    u = s - i
    return (-f[i] * (u - 1) * (u - 2) * (u - 3) / 6 + f[i + 1] * u * (u - 2) * (u - 3) / 2
            - f[i + 2] * u * (u - 1) * (u - 3) / 2 + f[i + 3] * u * (u - 1) * (u - 2) / 6)


GRID = np.linspace(0, 1, M + 1)
K = np.arange(1, TERMS + 1)
FINE = np.linspace(0, 1, 2001)
law, ERR = GRID.copy(), []
for _ in range(STEPS + 1):
    ERR.append(float(np.max(np.abs(at(law, FINE) - np.log2(1 + FINE)))))
    heads = at(law, 1 / K).sum() - np.array([at(law, 1 / (K + t)).sum() for t in GRID])
    law = heads + GRID * at(law, 1 / (TERMS + 0.5 + GRID / 2))
assert all(abs(e - v) < 6e-5 for e, v in zip(ERR, (0.0861, 0.0305, 0.0087, 0.0027, 0.0008, 0.0002)))
assert abs(ERR[8] / ERR[7] - WIRSING) < 0.01
assert all(e < THETA ** n * math.log(2) for n, e in enumerate(ERR))
Y = [math.log10(e) for e in ERR]

ALT = ("A graph with a logarithmic scale from 1 down to 10 to the minus 6. Nine dots fall from 0.086 to 7 times 10 to "
       "the minus 6, near a steep straight line. A dashed line above the dots falls slowly from 0.69 to 0.08.")


@figure("n16-gkm-kuzmin", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def kuzmin(c):
    for y in range(-6, 1):
        c.segment((0, y), (STEPS + 0.3, y), color="light", width=0.4)
        c.label((0, y), "1" if y == 0 else f"10^{{{y}}}", pos="left", size="scriptsize", gap=4)
    c.segment((0, -6), (0, 0.2), color="ink", width=0.5)
    c.arrow((0, -6), (STEPS + 0.6, -6), color="ink", width=0.5)
    c.label((STEPS + 0.6, -6), "n", pos="right", size="footnotesize")
    for n in range(0, STEPS + 1, 2):
        c.tick((n, -6), (0, 1))
        c.label((n, -6), str(n), pos="below", size="scriptsize", gap=4)
    slope, bound = math.log10(WIRSING), math.log10(THETA)
    c.segment((0, Y[8] - 8 * slope), (STEPS, Y[8]), color="ink", width=0.9)
    c.segment((0, math.log10(math.log(2))), (STEPS, math.log10(math.log(2)) + STEPS * bound), color="ink", width=0.9,
              dash="dashed")
    for n, y in enumerate(Y):
        c.point((n, y), color="accent", r=2.0)
    c.label((5, math.log10(math.log(2)) + 5 * bound), r"\theta^n \log 2", pos="below", size="footnotesize", gap=6)
