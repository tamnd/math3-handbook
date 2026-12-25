"""N12, Chapter 10, fig:schr-virial. The energy of a dilated eigenvector.

psi_s(x) = s^(n/2) psi(s x). (a) The ground state e^(-|x|/2) of -Delta - 1/|x|: E(s) = s^2/4 - s/2, with the kinetic
part s^2/4 and the potential part -s/2 dashed, and the minimum -1/4 at s = 1. (b) The ground state of
-d^2/dx^2 + x^2: E(s) = s^2/2 + 1/(2 s^2), with the minimum 1 at s = 1. The program computes both energies by
numerical integrals at s = 0.5, 1, 2 and checks them against the formulas.
"""

import numpy as np

from mhb.figlib import FULL, figure

R = np.linspace(0, 80, 160001)
DR = R[1] - R[0]


def trap(f, h):
    return (np.sum(f) - (f[0] + f[-1]) / 2) * h
X = np.linspace(-12, 12, 48001)
DX = X[1] - X[0]


def hydrogen(s):
    u = R * np.exp(-s * R / 2)
    du = (1 - s * R / 2) * np.exp(-s * R / 2)
    nrm = trap(u * u, DR)
    return trap(du * du, DR) / nrm, -trap(R * np.exp(-s * R), DR) / nrm


def oscillator(s):
    f = np.exp(-(s * X) ** 2 / 2)
    df = -s * s * X * f
    nrm = np.sum(f * f) * DX
    return np.sum(df * df) * DX / nrm, np.sum(X * X * f * f) * DX / nrm


for s in (0.5, 1.0, 2.0):
    t, v = hydrogen(s)
    assert abs(t - s * s / 4) < 1e-6 and abs(v + s / 2) < 1e-6
    t, v = oscillator(s)
    assert abs(t - s * s / 2) < 1e-6 and abs(v - 1 / (2 * s * s)) < 1e-6

ALT = ("Two panels. Left: against s from 0 to 2.6, a solid parabola s^2/4 - s/2 with its lowest point -1/4 at "
       "s = 1, a dashed rising parabola s^2/4 and a dashed falling line -s/2. Right: against s from 0.35 to 2.6, "
       "the curve s^2/2 + 1/(2 s^2), large near 0, with its lowest point 1 at s = 1, then rising.")


@figure("n12-schr-virial", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def virial(a, b):
    a.axes(0, 2.6, -1.2, 1.4, xlabel="s", ylabel="", xticks=[1, 2], yticks=[-1, -0.25, 1],
           yticklabels=["-1", "-\\tfrac14", "1"], over=0.15, bare="x2")
    a.label((2, 0), "2", pos="below right", size="footnotesize")
    a.function(lambda s: s * s / 4 - s / 2, 0, 2.6, color="series1", width=0.9)
    a.function(lambda s: s * s / 4, 0, 2.35, color="series2", width=0.6, dash="dashed")
    a.function(lambda s: -s / 2, 0, 2.4, color="series3", width=0.6, dash="dashed")
    a.point((1, -0.25), color="series1", r=1.4)
    a.label((2.35, 2.35 ** 2 / 4), "T", pos="right", size="scriptsize", color="series2")
    a.label((2.4, -1.2), "V", pos="right", size="scriptsize", color="series3")
    a.label((2.6, 2.6 ** 2 / 4 - 1.3), "E", pos="right", size="scriptsize", color="series1")
    b.axes(0, 2.6, 0, 3.4, xlabel="s", ylabel="", xticks=[1, 2], yticks=[1, 2, 3], over=0.15)
    b.function(lambda s: s * s / 2 + 1 / (2 * s * s), 0.39, 2.4, color="series1", width=0.9)
    b.point((1, 1), color="series1", r=1.4)
    b.segment((0, 1), (1, 1), color="muted", width=0.5, dash="dashed")
    a.caption = r"$E(s) = \frac{s^2}{4} - \frac{s}{2}$"
    b.caption = r"$E(s) = \frac{s^2}{2} + \frac{1}{2s^2}$"
