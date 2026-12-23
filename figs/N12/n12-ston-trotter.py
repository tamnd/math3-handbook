"""N12, Chapter 5, fig:ston-trotter. Lie and Strang products for A = sigma_x and B = sigma_z at t = 1.

The Lie error is ||(exp(iA/n) exp(iB/n))^n - exp(i(A + B))|| and the Strang error is
||(exp(iA/2n) exp(iB/n) exp(iA/2n))^n - exp(i(A + B))||, in the operator norm, for n = 1, 2, 4, ..., 1024.
(a) log10 of both errors against log10 n, with the lines c_1/n and c_2/n^2 dashed, where c_1 = 0.698 and c_2 = 0.274
are fitted at n = 1024. (b) The ratios of the error at n to the error at 2n. The program checks that n times the Lie
error and n^2 times the Strang error settle at these constants, and that the ratios at the end are 2 and 4 within
one percent.
"""

import numpy as np

from mhb.figlib import FULL, figure

SX = np.array([[0, 1], [1, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)


def expi(m, s):
    w, v = np.linalg.eigh(m)
    return v @ np.diag(np.exp(1j * s * w)) @ v.conj().T


EXACT = expi(SX + SZ, 1.0)
NS = [2 ** k for k in range(11)]
LIE, STRANG = [], []
for n in NS:
    lie = np.linalg.matrix_power(expi(SX, 1 / n) @ expi(SZ, 1 / n), n)
    half = expi(SX, 1 / (2 * n))
    strang = np.linalg.matrix_power(half @ expi(SZ, 1 / n) @ half, n)
    LIE.append(float(np.linalg.norm(lie - EXACT, 2)))
    STRANG.append(float(np.linalg.norm(strang - EXACT, 2)))
assert abs(NS[-1] * LIE[-1] - NS[-2] * LIE[-2]) < 1e-5 and 0.69 < NS[-1] * LIE[-1] < 0.71
RL = [LIE[i] / LIE[i + 1] for i in range(len(NS) - 1)]
RS = [STRANG[i] / STRANG[i + 1] for i in range(len(NS) - 1)]
assert abs(RL[-1] - 2) < 0.02 and abs(RS[-1] - 4) < 0.04
C1, C2 = LIE[-1] * NS[-1], STRANG[-1] * NS[-1] ** 2
assert 0.27 < C2 < 0.28 and abs(STRANG[-2] * NS[-2] ** 2 - C2) < 1e-3
LN = [float(np.log10(n)) for n in NS]

ALT = ("Two panels. Left: on logarithmic axes, the Lie errors fall along a dashed line of slope -1 to about "
       "7 times 10^-4 at n = 1024, and the Strang errors fall along a dashed line of slope -2 to about 3 times 10^-7. "
       "Right: the ratio of successive errors against log10 n, settling at 2 for Lie and at 4 for Strang.")


@figure("n12-ston-trotter", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def trotter(a, b):
    a.axes(0, 3.1, -8, 0.5, xlabel=r"\log_{10} n", ylabel=r"\log_{10}", xticks=[1, 2, 3], yticks=[-6, -4, -2],
           origin=(0, -8), zero="")
    a.curve([(0, float(np.log10(C1))), (3.1, float(np.log10(C1)) - 3.1)], color="ink", width=0.7, dash="dashed")
    a.curve([(0, float(np.log10(C2))), (3.1, float(np.log10(C2)) - 6.2)], color="ink", width=0.7, dash="dashed")
    a.curve([(x, float(np.log10(e))) for x, e in zip(LN, LIE)], color="series1")
    a.curve([(x, float(np.log10(e))) for x, e in zip(LN, STRANG)], color="series2")
    for x, e in zip(LN, LIE):
        a.point((x, float(np.log10(e))), color="series1", r=1.2)
    for x, e in zip(LN, STRANG):
        a.point((x, float(np.log10(e))), color="series2", r=1.2)
    a.label((LN[-1], float(np.log10(LIE[-1]))), "Lie", pos="below left", size="scriptsize",
            color="series1", math=False)
    a.label((LN[-1], float(np.log10(STRANG[-1]))), "Strang", pos="below left", size="scriptsize",
            color="series2", math=False)
    b.axes(0, 3.1, 0, 5, xlabel=r"\log_{10} n", ylabel="", xticks=[1, 2, 3], yticks=[2, 4])
    for lev in (2, 4):
        b.curve([(0, lev), (3.1, lev)], color="ink", width=0.7, dash="dashed")
    b.curve([(x, r) for x, r in zip(LN[:-1], RL)], color="series1")
    b.curve([(x, r) for x, r in zip(LN[:-1], RS)], color="series2")
    for x, r in zip(LN[:-1], RL):
        b.point((x, r), color="series1", r=1.2)
    for x, r in zip(LN[:-1], RS):
        b.point((x, r), color="series2", r=1.2)
    a.caption = "the errors at $t = 1$"
    b.caption = "error at $n$ over error at $2n$"
