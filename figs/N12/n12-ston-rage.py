"""N12, Chapter 5, fig:ston-rage. A bound state and a scattering state of H = -d^2/dx^2 - 2 sech^2 x.

psi = sech(x)/sqrt 2 has H psi = -psi, so its mass in [-5, 5] is tanh 5 for all t. The scattering state is the packet
exp(-x^2/2 + 2ix) with its component along psi removed, normalized. It is evolved by the Strang split step method of
alg:ston-split-step on the periodic box [-100, 100) with 4096 points and the step 0.005, up to t = 8. (a) Its density
at t = 0, 2 and 4, with the potential -2 sech^2 x drawn at a quarter of its depth (dashed). (b) The mass in
[-5, 5] against t, for psi (the constant tanh 5) and for the scattering state. The program checks that the discrete H
nearly fixes psi up to the factor -1, that the computed norm is kept to rounding, that the component along psi stays
below 1e-5, and that the mass in [-5, 5] falls from 1 to below 0.03 by t = 8.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, L, TAU, TEND = 4096, 200.0, 0.005, 8.0
X = -L / 2 + L * np.arange(N) / N
H = L / N
XI = np.fft.fftfreq(N, d=H)
V = -2 / np.cosh(X) ** 2
PSI = 1 / np.cosh(X) / np.sqrt(2)
assert abs(np.sum(PSI ** 2) * H - 1) < 1e-12
HPSI = np.fft.ifft(4 * np.pi ** 2 * XI ** 2 * np.fft.fft(PSI)).real + V * PSI
assert np.abs(HPSI + PSI).max() < 1e-10, ("eigen", np.abs(HPSI + PSI).max())

U = np.exp(-X ** 2 / 2 + 2j * X)
U = U - np.sum(PSI * U) * H * PSI
U = U / np.sqrt(np.sum(np.abs(U) ** 2) * H)
NORM0 = 1.0
WIN = np.abs(X) <= 5
HALF = np.exp(-0.5j * TAU * V)
KIN = np.exp(-4j * np.pi ** 2 * TAU * XI ** 2)
STEPS = int(round(TEND / TAU))
SNAP = {0.0: np.abs(U) ** 2}
MT, MASS = [0.0], [float(np.sum(np.abs(U[WIN]) ** 2) * H)]
for k in range(1, STEPS + 1):
    U = HALF * np.fft.ifft(KIN * np.fft.fft(HALF * U))
    t = k * TAU
    if k % 10 == 0:
        MT.append(t)
        MASS.append(float(np.sum(np.abs(U[WIN]) ** 2) * H))
    if k in (400, 800):
        SNAP[t] = np.abs(U) ** 2
    assert abs(np.sum(PSI * U) * H) < 1e-5, ("leak", abs(np.sum(PSI * U) * H))
assert abs(np.sum(np.abs(U) ** 2) * H - NORM0) < 1e-10
assert MASS[-1] < 0.03 and MASS[0] > 0.8
assert abs(np.sum(PSI[WIN] ** 2) * H - np.tanh(5)) < 1e-2
SHOW = (X >= -20) & (X <= 30)

ALT = ("Two panels. Left: on x from -20 to 30, the dashed well -2 sech^2 x at a quarter of its depth, a density with "
       "two peaks of height 0.38 near the origin at t = 0, and at t = 2 and t = 4 lower, wider densities moving to "
       "the right, with a small part moving left. Right: against t from 0 to 8, a flat line just below 1 for the "
       "bound state, and the mass of the scattering state in [-5, 5] falling from 1 to about 0.23 at t = 2 and 0.02 "
       "at t = 8.")


@figure("n12-ston-rage", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def rage(a, b):
    a.axes(-20, 30, -0.55, 0.45, xlabel="x", ylabel="", xticks=[-10, 0, 10, 20],
           yticks=[-0.5, 0.2, 0.4], origin=(-20, 0), zero="")
    a.curve([(float(x), float(v)) for x, v in zip(X[SHOW], V[SHOW] / 4)], color="ink", width=0.7, dash="dashed")
    for (t, d), col in zip(sorted(SNAP.items()), ("series1", "series2", "series3")):
        a.curve([(float(x), float(y)) for x, y in zip(X[SHOW], d[SHOW])], color=col)
    for t, col in ((2.0, "series2"), (4.0, "series3")):
        i = int(np.argmax(SNAP[t]))
        a.label((float(X[i]), float(SNAP[t][i])), f"t = {t:.0f}", pos="above", size="scriptsize", color=col)
    b.axes(0, 8, 0, 1.15, xlabel="t", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.5, 1])
    b.curve([(0, float(np.tanh(5))), (8, float(np.tanh(5)))], color="series1")
    b.curve(list(zip(MT, MASS)), color="series2")
    b.label((8, float(np.tanh(5))), r"\psi", pos="below left", size="scriptsize", color="series1")
    b.label((2.0, 0.24), "the packet", pos="above right", size="scriptsize", color="series2", math=False)
    a.caption = r"$|e^{-itH_V} x|^2$ at $t = 0, 2, 4$"
    b.caption = r"the mass in $[-5, 5]$"
