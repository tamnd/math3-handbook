"""N12, Chapter 9, fig:mmax-coulomb. Trial functions at doubling scales for -Delta - 1/|x|.

phi is the radial bump C exp(-1/((r - 1)(2 - r))) on 1 < r < 2, normalized in L^2(R^3), and
phi_R(x) = R^(-3/2) phi(x/R). (a) The radial profiles of phi_R for R = 1, 2, 4, 8. (b) R times the energy
<phi_R, H phi_R> = a/R^2 - b/R, divided by b, that is R_0/(2R) - 1 with R_0 = 2a/b, against log2(R/R_0), with the
scales R_k = 2^k R_0 of the proof as dots. The program computes a = ||grad phi||^2 and b = int phi^2/|x| and checks
the scaling law for R = 3 against numerical integrals.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def bump(r):
    out = np.zeros_like(r)
    m = (r > 1) & (r < 2)
    out[m] = np.exp(-1 / ((r[m] - 1) * (2 - r[m])))
    return out


RR = np.linspace(0.5, 2.5, 200001)
DR = RR[1] - RR[0]
C = 1 / math.sqrt(np.sum(bump(RR) ** 2 * 4 * math.pi * RR ** 2) * DR)


def phi(r, scale=1.0):
    return scale ** -1.5 * C * bump(r / scale)


def energy_parts(scale):
    r = scale * RR
    h = scale * DR
    y = phi(r, scale)
    dy = np.gradient(y, h)
    norm = np.sum(y * y * 4 * math.pi * r * r) * h
    kin = np.sum(dy * dy * 4 * math.pi * r * r) * h
    pot = np.sum(y * y / r * 4 * math.pi * r * r) * h
    return norm, kin, pot


N1, A, B = energy_parts(1.0)
N3, A3, B3 = energy_parts(3.0)
assert abs(N1 - 1) < 1e-9 and abs(N3 - 1) < 1e-9
assert abs(A3 - A / 9) < 1e-5 * A and abs(B3 - B / 3) < 1e-8
assert 0.5 < B < 1 and A > 1
R0 = 2 * A / B
for k in range(4):
    rk = 2 ** k * R0
    assert A / rk ** 2 - B / rk <= -B / (2 * rk) + 1e-15

ALT = ("Two panels. Left: four bumps against r from 0 to 17, supported on (1, 2), (2, 4), (4, 8) and (8, 16), each "
       "lower and wider than the one before. Right: the curve R_0/(2R) - 1 against log2(R/R_0) from -2 to 4, "
       "falling from 1 through 0 at R = a/b towards -1, with four dots at R_0, R_1, R_2, R_3 at heights -1/2, "
       "-3/4, -7/8 and -15/16, all on or below a dashed line at -1/2.")

COLS = ("series1", "series2", "series3", "series4")


@figure("n12-mmax-coulomb", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def coulomb(a, b):
    top = float(phi(np.array([1.5]))[0])
    a.axes(0, 17, 0, 1.15 * top, xlabel="r", ylabel="", xticks=[1, 2, 4, 8, 16], yticks=(), over=0.8)
    for k, col in enumerate(COLS):
        s = 2.0 ** k
        r = np.linspace(s, 2 * s, 121)
        a.curve(list(zip(r.tolist(), phi(r, s).tolist())), color=col, width=0.8)
        a.label((1.5 * s, float(phi(np.array([1.5 * s]), s)[0])), f"\\varphi_{{{int(s)}}}", pos="above right",
                size="scriptsize", color=col)
    b.axes(-2, 4.6, -1.1, 1.1, xlabel="R", ylabel="", xticks=[-1, 0, 1, 2, 3],
           xticklabels=["a/b", "R_0", "R_1", "R_2", "R_3"], yticks=[-1, -0.5, 0.5, 1], origin=(-2, 0), over=0.3,
           bare="x-1")
    b.label((-1, 0), "a/b", pos="above right", size="footnotesize")
    b.function(lambda t: 2 ** (-t) / 2 - 1, -2, 4, n=200, color="series1", width=0.9)
    b.segment((-2, -0.5), (4, -0.5), color="muted", width=0.5, dash="dashed")
    for k in range(4):
        b.point((k, 2 ** (-k) / 2 - 1), color="series2", r=1.5)
    a.caption = r"$\varphi_R$ for $R = 1, 2, 4, 8$"
    b.caption = r"$R \langle \varphi_R, H \varphi_R \rangle / b$"
