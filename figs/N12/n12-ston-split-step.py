"""N12, Chapter 5, fig:ston-split-step. A packet hits a barrier, computed by the Strang split step method.

The equation i u_t = -u_xx + V u with V = 4 exp(-x^2) and u(0) = exp(-(x + 10)^2/4 + 2ix) is solved by
alg:ston-split-step on the periodic box [-100, 100) with 4096 points and the step 0.005, up to t = 5. The packet has
mean energy about 4.25, near the top 4 of the barrier. (a) The density at t = 0, 1.5, 2.5, 3.5 and 5, with the barrier
drawn at a quarter of its height (dashed). (b) The squared norm divided by its value at t = 0, and the fractions of
it on x < 0 and x > 0. The program checks that the norm is kept to rounding, that the solution stays far from the ends
of the box, and that at t = 5 the packet has split, with more than 20 percent on each side.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, L, TAU, TEND = 4096, 200.0, 0.005, 5.0
X = -L / 2 + L * np.arange(N) / N
H = L / N
XI = np.fft.fftfreq(N, d=H)
V = 4 * np.exp(-X ** 2)
U = np.exp(-(X + 10) ** 2 / 4 + 2j * X)
NORM0 = float(np.sum(np.abs(U) ** 2) * H)
assert abs(NORM0 - np.sqrt(2 * np.pi)) < 1e-12
HALF = np.exp(-0.5j * TAU * V)
KIN = np.exp(-4j * np.pi ** 2 * TAU * XI ** 2)
TIMES = (0.0, 1.5, 2.5, 3.5, 5.0)
SNAP = {0.0: np.abs(U) ** 2}
NT, TOTAL, LEFT, RIGHT = [0.0], [1.0], [1.0], [0.0]
EDGE = np.abs(X) > 80
for k in range(1, int(round(TEND / TAU)) + 1):
    U = HALF * np.fft.ifft(KIN * np.fft.fft(HALF * U))
    t = k * TAU
    if k % 10 == 0:
        d = np.abs(U) ** 2 * H
        NT.append(t)
        TOTAL.append(float(d.sum() / NORM0))
        LEFT.append(float(d[X < 0].sum() / NORM0))
        RIGHT.append(float(d[X > 0].sum() / NORM0))
    for s in TIMES[1:]:
        if k == int(round(s / TAU)):
            SNAP[s] = np.abs(U) ** 2
assert max(abs(v - 1) for v in TOTAL) < 1e-12
assert (np.abs(U[EDGE]) ** 2).max() < 1e-12
assert LEFT[-1] > 0.2 and RIGHT[-1] > 0.2
SHOW = (X >= -30) & (X <= 30)

ALT = ("Two panels. Left: on x from -30 to 30, a dashed bump at the origin for the barrier, a packet of height 1 "
       "at x = -10 at t = 0, and later densities: the packet reaches the barrier, then splits into a reflected part "
       "moving left and a transmitted part moving right, both lower and wider. Right: against t from 0 to 5, a flat "
       "line at 1 for the norm, the fraction on x < 0 falling from 1, and the fraction on x > 0 rising from 0; they "
       "cross near t = 3 and level off at about 0.46 and 0.54.")


@figure("n12-ston-split-step", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def split_step(a, b):
    a.axes(-30, 30, 0, 1.1, xlabel="x", ylabel="", xticks=[-20, -10, 0, 10, 20],
           yticks=[0.5, 1], origin=(-30, 0), zero="")
    a.curve([(float(x), float(v / 4)) for x, v in zip(X[SHOW], V[SHOW])], color="ink", width=0.7, dash="dashed")
    cols = ("series1", "series2", "series3", "series4", "series5")
    for s, col in zip(TIMES, cols):
        a.curve([(float(x), float(y)) for x, y in zip(X[SHOW], SNAP[s][SHOW])], color=col)
    a.label((-10, 1.0), "t = 0", pos="right", size="scriptsize", color="series1")
    i5 = int(np.argmax(np.where(X > 0, SNAP[5.0], 0)))
    a.label((float(X[i5]), float(SNAP[5.0][i5])), "t = 5", pos="above", size="scriptsize", color="series5")
    b.axes(0, 5, 0, 1.15, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[0.5, 1])
    b.curve(list(zip(NT, TOTAL)), color="series1")
    b.curve(list(zip(NT, LEFT)), color="series2")
    b.curve(list(zip(NT, RIGHT)), color="series3")
    b.label((5, LEFT[-1]), "x < 0", pos="below left", size="scriptsize", color="series2")
    b.label((5, RIGHT[-1]), "x > 0", pos="above left", size="scriptsize", color="series3")
    a.caption = r"$|u(t, x)|^2$"
    b.caption = "norm and the masses on each side"
