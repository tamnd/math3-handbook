"""N12, Chapter 12, fig:scat-opening. A packet hits the well -sech^2 x and splits.

The packet psi_0(x) = c exp(-(x + 48)^2/256 + 0.4 i x) of ex:scat-packet is evolved under H = -d^2/dx^2 - sech^2 x
by the Strang split step method of alg:ston-split-step, with the step 0.01 on 4096 points of the periodic box
[-200, 200). The densities at t = 0, 30, 60, 90, 120 are drawn one above the other, each raised by 0.06, with the
well at the bottom at a fiftieth of its depth. The program checks that the norm is kept, that at t = 0 almost no
mass lies right of 0, that at t = 120 the mass right of 0 is 0.736 to three digits, and that this is within 0.002 of
the prediction 0.7376 of ex:scat-packet, the integral of |psi_0 hat|^2 |t|^2 with the exact |t|^2 of the well.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, L, TAU = 4096, 400.0, 0.01
X = -L / 2 + L * np.arange(N) / N
H = L / N
XI = np.fft.fftfreq(N, d=H)
V = -1 / np.cosh(X) ** 2
U = np.exp(-(X + 48) ** 2 / 256 + 0.4j * X)
U = U / np.sqrt(np.sum(np.abs(U) ** 2) * H)
HALF = np.exp(-0.5j * TAU * V)
KIN = np.exp(-4j * np.pi ** 2 * TAU * XI ** 2)
TIMES = (0, 30, 60, 90, 120)
SNAP = {0: np.abs(U) ** 2}
RIGHT0 = float(np.sum(np.abs(U[X > 0]) ** 2) * H)
for k in range(1, 12001):
    U = HALF * np.fft.ifft(KIN * np.fft.fft(HALF * U))
    if k % 3000 == 0:
        SNAP[k // 100] = np.abs(U) ** 2
assert abs(np.sum(np.abs(U) ** 2) * H - 1) < 1e-10
RIGHT = float(np.sum(np.abs(U[X > 0]) ** 2) * H)
assert RIGHT0 < 1e-6, RIGHT0

# the prediction: wave numbers k with density proportional to exp(-128 (k - 0.4)^2), and the exact |t|^2 of
# -a sech^2 x with a = 1, sinh^2(pi k) / (sinh^2(pi k) + cos^2(pi sqrt(1 + 4a) / 2))
K = np.linspace(0.0005, 1.2, 24000)
W = np.exp(-128 * (K - 0.4) ** 2)
T2 = np.sinh(np.pi * K) ** 2 / (np.sinh(np.pi * K) ** 2 + np.cos(np.pi * np.sqrt(5) / 2) ** 2)
PRED = float(np.sum(W * T2) / np.sum(W))
assert abs(PRED - 0.7376) < 5e-4, PRED
assert abs(RIGHT - PRED) < 2e-3, (RIGHT, PRED)
assert round(RIGHT, 3) == 0.736 and round(1 - RIGHT, 3) == 0.264, RIGHT

SHOW = (X >= -100) & (X <= 100)
STEP = 0.06

ALT = ("On x from -100 to 100, five density curves stacked from bottom to top and labelled t = 0, 30, 60, 90 and "
       "120 on the right, with a narrow dip for the well at the origin drawn below them. At t = 0 one smooth bump "
       "sits at x = -48. At t = 30 it is centred near x = -24. At t = 60 it lies over the well, with tall narrow "
       "ripples on its left side. At t = 90 a larger bump near x = 24 moves right and low ripples remain between "
       "x = -40 and 0. At t = 120 there is a larger bump near x = 48 and a low, wide bump near x = -48.")


@figure("n12-scat-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def opening(a):
    a.axes(-100, 100, -0.06, 0.33, xlabel="x", ylabel="", xticks=[-96, -48, 0, 48, 96], yticks=(),
           origin=(-100, -0.06), zero="", over=0.02)
    a.curve([(float(x), float(-0.025 + v / 50)) for x, v in zip(X[SHOW], V[SHOW])], color="ink", width=0.7)
    for j, t in enumerate(TIMES):
        d = SNAP[t]
        col = "series1" if j % 2 == 0 else "series2"
        base = j * STEP
        a.curve([(float(x), float(base + y)) for x, y in zip(X[SHOW], d[SHOW])], color=col)
        a.label((100, base), f"t = {t}", pos="right", size="scriptsize", color=col)
