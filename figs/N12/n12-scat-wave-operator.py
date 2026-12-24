"""N12, Chapter 12, fig:scat-wave-operator. The wave operator Omega_- computed as Omega(-300).

phi(x) = c exp(-x^2/256 + 0.4 i x) is the free packet at t = 0. Its free motion exp(-itH_0) phi is exact in Fourier
variables. The state chi = exp(300 i H_0) phi, the free packet at t = -300, is evolved under H = -d^2/dx^2 - sech^2 x
by the Strang split step method with the step 0.01 on 16384 points of [-600, 600), from t = -300 to t = 0. Since
exp(-itH) psi = exp(-i(t + 300)H) chi for psi = Omega(-300) phi, this run gives exp(-itH) psi for t in [-300, 0].
(a) The two densities at t = -60 and t = 0. (b) The base-10 logarithm of the distance between the true and the free
motion against t in [-240, 0]; at t = -300 it is 0 by construction, so that end is left out. The program checks
that the norm is kept, that the distance at t = 0 is above 0.3, and that it falls by a factor above 10 from t = 0
to t = -60 and keeps falling to t = -240.
"""

import numpy as np

from mhb.figlib import FULL, figure

N, L, TAU, T0 = 16384, 1200.0, 0.01, 300.0
X = -L / 2 + L * np.arange(N) / N
H = L / N
XI = np.fft.fftfreq(N, d=H)
V = -1 / np.cosh(X) ** 2
PHI = np.exp(-X ** 2 / 256 + 0.4j * X)
PHI = PHI / np.sqrt(np.sum(np.abs(PHI) ** 2) * H)
PHIHAT = np.fft.fft(PHI)


def free(t):
    """exp(-itH_0) phi, with -d^2/dx^2 the multiplier 4 pi^2 xi^2."""
    return np.fft.ifft(np.exp(-4j * np.pi ** 2 * t * XI ** 2) * PHIHAT)


U = free(-T0)
HALF = np.exp(-0.5j * TAU * V)
KIN = np.exp(-4j * np.pi ** 2 * TAU * XI ** 2)
STEPS = int(round(T0 / TAU))
DT, DIST, SNAP = [], [], {}
for k in range(1, STEPS + 1):
    U = HALF * np.fft.ifft(KIN * np.fft.fft(HALF * U))
    if k % 200 == 0:
        t = round(-T0 + k * TAU, 6)
        DT.append(t)
        DIST.append(float(np.sqrt(np.sum(np.abs(U - free(t)) ** 2) * H)))
        if t in (-60.0, 0.0):
            SNAP[t] = (np.abs(U) ** 2, np.abs(free(t)) ** 2)
assert abs(np.sum(np.abs(U) ** 2) * H - 1) < 1e-10
D = dict(zip(DT, DIST))
assert D[0.0] > 0.3, D[0.0]
assert D[-60.0] < D[0.0] / 10, (D[-60.0], D[0.0])
assert D[-240.0] < D[-120.0] < D[-60.0], (D[-240.0], D[-120.0], D[-60.0])
PTS = [(t, float(np.log10(d))) for t, d in zip(DT, DIST) if t >= -240]
LOW = min(p[1] for p in PTS)
assert LOW > -9, LOW
SHOW = (X >= -100) & (X <= 60)

ALT = ("Two panels. Left: on x from -100 to 60, at t = -60 a dashed and a solid bump that coincide near x = -48, "
       "so that only one bump is seen, and at t = 0 a dashed free bump centred at 0 and a solid curve of the true "
       "motion with a tall narrow peak near the origin and ripples on its left. Right: against t from -240 to 0, "
       "the base-10 logarithm of the distance between the true and the free motion, which wobbles near %.1f "
       "up to t = -180, climbs slowly to about %.1f at t = -120, and then rises steadily to about %g at t = 0."
       % (float(np.mean([p[1] for p in PTS if p[0] <= -180])), float(np.log10(D[-120.0])),
          round(PTS[-1][1], 1) + 0.0))


@figure("n12-scat-wave-operator", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def wave_operator(a, b):
    top = max(float(SNAP[t][j].max()) for t in SNAP for j in (0, 1))
    a.axes(-100, 60, 0, 1.15 * top, xlabel="x", ylabel="", xticks=[-96, -48, 0, 48], yticks=(),
           origin=(-100, 0), zero="", over=0.004)
    for t, col in ((-60.0, "series1"), (0.0, "series2")):
        true, fr = SNAP[t]
        a.curve([(float(x), float(y)) for x, y in zip(X[SHOW], true[SHOW])], color=col)
        a.curve([(float(x), float(y)) for x, y in zip(X[SHOW], fr[SHOW])], color=col, dash="dashed")
        i = int(np.argmax(fr))
        if t < 0:
            a.label((float(X[i]), float(fr[i])), f"t = {t:.0f}", pos="above", size="scriptsize", color=col)
        else:
            a.label((float(X[i]) + 12, float(fr[i])), f"t = {t:.0f}", pos="right", size="scriptsize", color=col)
    y0 = float(np.floor(LOW)) - 0.5
    b.axes(-240, 0, y0, 0.5, xlabel="t", ylabel="", xticks=[-240, -180, -120, -60],
           yticks=list(range(int(y0) + 1, 1)), origin=(-240, y0), zero="", over=0.3)
    b.curve(PTS, color="series1")
    a.caption = r"$|e^{-itH_0} \varphi|^2$ and $|e^{-itH} \psi|^2$"
    b.caption = r"$\log_{10} \lVert e^{-itH} \psi - e^{-itH_0} \varphi \rVert$"
