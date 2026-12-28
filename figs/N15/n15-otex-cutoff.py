"""N15, Chapter 12, fig:otex-cutoff. The cut-off function of lem:otex-tail for T = 3, and the ring where alpha lives.

The program computes the function with the formula of the proof and checks that it goes from 0 to 1, that q is at least
1, and that the ring has the radii exp(-1.7) and exp(-1.5).
"""

import numpy as np

from mhb.figlib import figure

T, ETA = 3.0, 0.4


def s(t):
    return t + np.exp(-t) - 1


def d2h(t):
    return ((1 - np.exp(-t)) ** 2 - s(t) * np.exp(-t)) / s(t) ** 2


u = np.linspace(T, T + ETA, 4001)
du = u[1] - u[0]


def cumulative(y):
    return np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2) * du])


x = (u - T) / ETA
b = np.zeros_like(x)
b[1:-1] = np.exp(-1 / (x[1:-1] * (1 - x[1:-1])))
b /= cumulative(b)[-1]
k = 1 - cumulative(b)
hT0, gT = -np.log(s(T)), -np.log(s(T)) + np.log(1 - np.exp(-T))
first = -(1 - np.exp(-T)) / s(T)
mu = -first - cumulative(d2h(u) * k)[-1]
hT = hT0 + cumulative(first + cumulative(d2h(u) * k + mu * b))
weight = mu * b * np.exp(hT - 2 * gT)
q = cumulative(weight)[-1]
CHI = cumulative(weight) / q
assert mu > 0 and CHI[0] == 0 and np.isclose(CHI[-1], 1) and np.all(np.diff(CHI) >= 0)
INNER, OUTER = np.exp(-(T + ETA) / 2), np.exp(-T / 2)
assert np.isclose(INNER, 0.1827, atol=1e-4) and np.isclose(OUTER, 0.2231, atol=1e-4)

ALT = ("Two pictures. Left: a curve that is 0 up to t = 3, goes up to 1 between 3 and 3.4 and stays 1. Right: the unit "
       "disc with a thin shaded ring around the center. The disc inside the ring has the label 1, and the part of the disc "
       "outside the ring has the label 0. An arrow from the letter alpha points at the ring.")


@figure("n15-otex-cutoff", size=(5.05, 2.2), panels=2, share=False, alt=ALT)
def draw(a, c):
    k1 = 2.0
    f = lambda t, y: (k1 * (t - 2), 1.9 * y)  # noqa: E731
    a.view(-0.7, 5.4, -0.75, 2.75)
    a.path([(0, 0), (4.6, 0)], color="ink", width=0.5, arrow="->")
    a.path([(0, 0), (0, 2.35)], color="ink", width=0.5, arrow="->")
    a.label((4.6, 0), "t", pos="right", gap=2)
    a.label((0, 2.35), r"\chi_T", pos="above", gap=2, color="accent")
    for t0, lab in ((2, "2"), (3, "3"), (4, "4")):
        a.tick(f(t0, 0), (0, 1))
        a.label(f(t0, 0), lab, pos="below", size="footnotesize", gap=3)
    a.tick(f(2, 1), (1, 0))
    a.label(f(2, 1), "1", pos="left", size="footnotesize", gap=3)
    a.path([f(2, 1), f(T + ETA, 1)], color="muted", width=0.4, dash="dotted")
    a.path([f(2, 0), f(T, 0)] + [f(p, v) for p, v in zip(u[::80], CHI[::80])] + [f(4.2, 1)], color="accent", width=1.4)
    c.view(-1.25, 1.75, -1.12, 1.12)
    c.circle((0, 0), 1, color="ink", width=0.9)
    c.circle((0, 0), OUTER, color="accent", width=0.6, fill="accent!45", layer=1)
    c.circle((0, 0), INNER, color="accent", width=0.6, fill="white", layer=1.2)
    c.label((0, 0), "1", pos="center", size="footnotesize")
    c.label((-0.62, 0.0), "0", pos="center", size="footnotesize")
    c.path([(0.62, 0.42), (0.2, 0.135)], color="ink", width=0.6, arrow="->")
    c.label((0.62, 0.42), r"\alpha", pos="above right", gap=1.5)
    c.label((0.75, -0.72), r"\Delta", pos="below right", gap=3)
    a.caption, c.caption = r"the function $\chi_T$", "the plane of $z_n$"
