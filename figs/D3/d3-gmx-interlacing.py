"""D3, Chapter 10, fig:gmx-interlacing. The eigenvalues of the path P_5 and of P_4 = P_5 - v, on two lines.

The method: the program finds the eigenvalues with numpy, checks that those of P_5 are sqrt3, 1, 0, -1, -sqrt3 and
those of P_4 are +-1.618 and +-0.618 (to three places), and checks the interlacing
lambda_i(P_5) >= lambda_i(P_4) >= lambda_{i+1}(P_5) for i = 1, ..., 4.
"""

import math

import numpy as np

from mhb.figlib import figure, style


def path(n):
    a = np.zeros((n, n))
    for i in range(n - 1):
        a[i, i + 1] = a[i + 1, i] = 1
    return sorted(np.linalg.eigvalsh(a), reverse=True)


L5, L4 = path(5), path(4)
assert np.allclose(L5, [math.sqrt(3), 1, 0, -1, -math.sqrt(3)])
assert np.allclose(np.round(L4, 3), [1.618, 0.618, -0.618, -1.618])
assert all(L5[i] >= L4[i] >= L5[i + 1] for i in range(4))

ALT = ("Two horizontal lines with ticks from -2 to 2, the upper one labelled P5 and the lower one P4. The upper line "
       "has five dots at minus root 3, -1, 0, 1 and root 3, with thin dashed lines down to the lower line. The lower "
       "line has four dots at about -1.618, -0.618, 0.618 and 1.618, one in each gap between the dashed lines.")

YU, YL = 0.0, -1.0


@figure("d3-gmx-interlacing", size=(3.7, 1.2), alt=ALT)
def interlacing(c):
    for y, name in ((YU, "P_5"), (YL, "P_4")):
        c.segment((-2.3, y), (2.3, y), color="muted", width=style.CONSTR)
        c.label((-2.45, y), name, pos="left")
        for x in range(-2, 3):
            c.segment((x, y - 0.05), (x, y + 0.05), color="muted", width=style.CONSTR)
    for x in range(-2, 3):
        c.label((x, YL - 0.05), str(x), pos="below", size="footnotesize")
    for v in L5:
        c.segment((v, YU), (v, YL), color="series1", width=style.CONSTR, dash="dashed")
        c.point((v, YU), color="series1", r=2.2)
    for v in L4:
        c.point((v, YL), color="series2", r=2.2)
