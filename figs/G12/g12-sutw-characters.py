"""G12, Chapter 6, fig:sutw-characters.

The characters of V_0, ..., V_5 on d(t) for 0 <= t <= pi.

The program checks the sum of exponentials against sin((m + 1)t)/sin t, the values m + 1 and (-1)^m (m + 1) at the ends,
and that the character of V_m has m zeros.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, math.pi, 241)


def chi(m, t):
    return sum(np.cos((m - 2 * j) * t) for j in range(m + 1))


for m in range(6):
    v = chi(m, T)
    assert np.allclose(v[1:-1], np.sin((m + 1) * T[1:-1]) / np.sin(T[1:-1]))
    assert abs(v[0] - (m + 1)) < 1e-12 and abs(v[-1] - (-1) ** m * (m + 1)) < 1e-9
    s = np.sign(chi(m, np.linspace(0, math.pi, 1000)))
    assert np.sum(s[1:] != s[:-1]) == m
ALT = ("Six curves over the interval from 0 to pi. They start at the heights 1 to 6 and end at 1, -2, 3, -4, 5 and -6, with "
       "more waves for larger m.")


@figure("g12-sutw-characters", size=(0.95 * FULL, 3.0), aspect="auto", alt=ALT)
def picture(c):
    c.axes(0, math.pi, -6, 6, xlabel="t", ylabel="", xticks=[math.pi / 2, math.pi], over=0.32,
           xticklabels=["", ""], yticks=[-6, -4, -2, 1, 2, 3, 4, 5, 6])
    c.path([(math.pi / 2, 0), (math.pi / 2, -2.2)], color="muted", width=0.4, layer=1)
    c.label((math.pi / 2, -2.2), r"\frac{\pi}2", pos="below", gap=2, size="footnotesize")
    c.label((math.pi, 0), r"\pi", pos="below right", gap=3, size="footnotesize")
    for m in range(6):
        c.curve(np.stack([T, chi(m, T)], axis=1), color="accent" if m % 2 == 0 else "ink",
                width=1.3 if m % 2 == 0 else 0.8)
        c.label((math.pi, float(chi(m, math.pi))), rf"\chi_{m}", pos="right", gap=3,
                color="accent" if m % 2 == 0 else "ink")
