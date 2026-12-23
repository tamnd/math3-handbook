"""G12, Chapter 6, fig:sutw-weights.

The weights of V_4 on a line, with the arrows of E and F and their factors.

The program computes the factors sqrt(j(m - j + 1)) and checks them with the operators -z2 d/dz1 and -z1 d/dz2 on the
polynomials p_j.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 4


def coefficient(j):
    """p_j = coefficient(j) z1^j z2^(M - j)."""
    return (-1) ** j / math.sqrt(math.factorial(M - j) * math.factorial(j))


UP = [math.sqrt(j * (M - j + 1)) for j in range(1, M + 1)]          # E p_j = UP[j - 1] p_(j-1)
for j in range(1, M + 1):
    assert abs(-j * coefficient(j) - UP[j - 1] * coefficient(j - 1)) < 1e-12            # E = -z2 d/dz1
    assert abs(-(M - j + 1) * coefficient(j - 1) - UP[j - 1] * coefficient(j)) < 1e-12  # F = -z1 d/dz2
NAMES = ["2", r"\sqrt6", r"\sqrt6", "2"]
assert np.allclose(UP, [2, math.sqrt(6), math.sqrt(6), 2])
ALT = ("Five dots on a line at -4, -2, 0, 2 and 4. Arrows above lead from each dot to the next one on the right, and arrows "
       "below lead back.")


@figure("g12-sutw-weights", size=(0.9 * FULL, 1.75), alt=ALT)
def picture(c):
    c.path([(-4.9, 0), (4.9, 0)], color="ink", width=0.5, layer=1.5)
    for j in range(M + 1):
        x = M - 2 * j
        c.point((x, 0), color="accent", r=2.4)
        c.label((x, 0), f"p_{j}", pos="above", gap=7, color="accent")
        c.label((x, 0), str(x), pos="below", gap=7, size="footnotesize")
    t = np.linspace(0, 1, 40)
    for j in range(1, M + 1):
        x = M - 2 * j
        xs, ys = x + 0.35 + 1.3 * t, 0.16 + 0.55 * np.sin(math.pi * t)
        c.path(np.stack([xs, ys], axis=1), color="accent", width=1.0, arrow="->")
        c.path(np.stack([xs[::-1], -ys], axis=1), color="ink", width=0.8, arrow="->")
        c.label((x + 1, 0.71), NAMES[j - 1], pos="above", gap=2.5)
        c.label((x + 1, -0.71), NAMES[j - 1], pos="below", gap=2.5)
    c.label((-4.6, 0.55), "E", pos="center", color="accent")
    c.label((-4.6, -0.55), "F", pos="center")
