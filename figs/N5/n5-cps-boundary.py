"""N5, Chapter 2, fig:cps-boundary.

The first 60 partial sums of sum z^n/n at z = -1, i and e^{2 pi i/3}, joined in order, with their limits
-Log(1 - z): -0.693, -0.347 + 0.785i and -0.549 + 0.524i. At z = 1 the sums are the harmonic numbers.

The method: the program computes the sums and the limits, checks the quoted digits, and checks that the 60th sum
is within 4/(60 |1 - z|) of the limit, the bound of the text.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

ZS = (-1, 1j, cmath.exp(2j * math.pi / 3))
COLS = ("series1", "series2", "series3")
N = 60


def sums(z):
    out, s = [0j], 0j
    for n in range(1, N + 1):
        s += z ** n / n
        out.append(s)
    return out


LIMS = [-cmath.log(1 - z) for z in ZS]
assert round(LIMS[0].real, 3) == -0.693 and abs(LIMS[0].imag) < 1e-15
assert (round(LIMS[1].real, 3), round(LIMS[1].imag, 3)) == (-0.347, 0.785)
assert (round(LIMS[2].real, 3), round(LIMS[2].imag, 3)) == (-0.549, 0.524)
for z, lim in zip(ZS, LIMS):
    assert abs(sums(z)[-1] - lim) <= 4 / (N * abs(1 - z))
ALT = ("Three zigzag paths starting at 0. The path for z = -1 jumps along the real axis and closes in on -0.693. The "
       "path for z = i turns in a square spiral toward -0.347 + 0.785i. The path for the cube root of unity turns "
       "in a triangular spiral toward -0.549 + 0.524i. The limits are dots.")


@figure("n5-cps-boundary", size=(WIDE, 2.2), aspect="equal", alt=ALT)
def boundary(a):
    a.view(-1.25, 0.45, -0.15, 1.15)
    a.axes(-1.15, 0.35, -0.1, 1.05, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1],
           yticks=[1])
    for z, col, lim in zip(ZS, COLS, LIMS):
        pts = [(w.real, w.imag) for w in sums(z)]
        a.polyline(pts, color=col, width=0.5)
        a.point((lim.real, lim.imag), color="ink")
    a.label((LIMS[0].real, 0), r"-\ln 2", pos="below", size="scriptsize")
    a.label((-0.2, 0.75), "z = i", pos="right", size="scriptsize", color=COLS[1])
    a.label((-0.95, 0.42), r"z = e^{2\pi i/3}", pos="below", size="scriptsize", color=COLS[2])
