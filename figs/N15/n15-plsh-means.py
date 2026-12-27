"""N15, Chapter 4, fig:plsh-means. The values of log |z - 1/2| on circles, and their means.

The program finds the means from sums over 4000 angles and compares them with max(log 1/2, log r).
"""

import numpy as np

from mhb.figlib import WIDE, figure

N = 4000
ANGLES = 2 * np.pi * (np.arange(N) + 0.5) / N


def v(r, t):
    return np.log(np.abs(r * np.exp(1j * t) - 0.5))


def formula(r):
    return np.maximum(np.log(0.5), np.log(r))


R = np.arange(1, 13) / 10
MEANS = np.array([v(r, ANGLES).mean() for r in R])
assert np.allclose(MEANS, formula(R), atol=2e-4)
T = np.linspace(0, 2 * np.pi, 401)
LOW = -3.0
MID = T[(T > 0) & (T < 2 * np.pi)]
MID = MID[v(0.5, MID) >= LOW]
assert v(0.5, 1e-9) < -20 and 0.05 < MID[0] < 0.12

ALT = ("Two charts. Left: three curves over the angle from 0 to 2 pi. The curve for the radius 0.3 rises from about "
       "-1.6 at both ends to about -0.2 in the middle. The curve for 0.5 falls below the frame at 0 and at 2 pi. "
       "The curve for 0.8 has the value -1.2 at both ends and is the highest in the middle. Right: the mean against "
       "r from 0 to 1.2. Dots lie on a line that is constant at -0.69 up to r = 0.5 and then rises to 0.18.")


@figure("n15-plsh-means", size=(WIDE, 2.2), panels=2, aspect="auto", share=False, alt=ALT)
def means(a, b):
    a.view(-0.9, 8.6, -3.35, 1.0)
    a.axes(0, 6.6, LOW, 0.6, xlabel=r"\theta", ylabel="", xticks=(), yticks=(-1, -2, -3), zero="0", over=0.25)
    a.tick((2 * np.pi, 0), (0, 1))
    a.label((2 * np.pi, 0), r"2\pi", pos="above", size="footnotesize")
    for r, col, w, t in ((0.3, "muted", 1.0, T), (0.5, "accent", 1.3, MID), (0.8, "ink", 1.0, T)):
        a.path(np.column_stack([t, v(r, t)]), color=col, width=w)
    a.label((T[-1], v(0.3, T[-1])), "0.3", pos="right", color="muted", size="footnotesize")
    a.label((T[-1], v(0.8, T[-1]) + 0.18), "0.8", pos="right", size="footnotesize")
    a.label((MID[-1], -2.7), "0.5", pos="right", color="accent", size="footnotesize")
    b.view(-0.22, 1.5, -1.15, 0.55)
    b.axes(0, 1.28, -1, 0.35, xlabel="r", ylabel="", xticks=(), yticks=(-0.5, -1), zero="0", over=0.08)
    for x in (0.5, 1):
        b.tick((x, 0), (0, 1))
        b.label((x, 0), str(x), pos="above", size="footnotesize")
    r = np.concatenate([[0.001, 0.5], np.linspace(0.5, 1.25, 80)])
    b.path(np.column_stack([r, formula(r)]), color="accent", width=1.2)
    for x, y in zip(R, MEANS):
        b.point((x, y), r=1.6)
    a.caption, b.caption = "values on circles", "means"
