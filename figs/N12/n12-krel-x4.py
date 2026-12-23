"""N12, Chapter 7, fig:krel-x4. Convergence of the Hermite matrix method.

The lowest eigenvalue of the n x n matrix of alg:krel-hermite-matrix. (a) For -d^2/dx^2 + x^4 against n = 4 to 40,
with the limit 1.0603620905 dashed. (b) log10 of the error against n, with the value for n = 100 as the
reference, for -d^2/dx^2 + x^4 and for -d^2/dx^2 + x^2 + x^4. Errors below 1e-14 are rounding and are not drawn.
The program checks the table of the chapter to 12 digits and that the values do not increase with n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def hermite_ground(n, c2, c4):
    m = n + 4
    x = np.zeros((m, m))
    for k in range(1, m):
        x[k - 1, k] = x[k, k - 1] = math.sqrt(k / 2)
    x2 = x @ x
    x4 = x2 @ x2
    h = (c2 - 1) * x2[:n, :n] + c4 * x4[:n, :n] + np.diag(2 * np.arange(n) + 1.0)
    return np.linalg.eigvalsh(h)[0]


TABLE = {4: (1.412602834411, 1.071091654200), 8: (1.394907011271, 1.065027659535),
         12: (1.392566045772, 1.060452950654), 16: (1.392355491642, 1.060387843121),
         20: (1.392353919521, 1.060365527703), 60: (1.392351641530, 1.060362090484)}
for n, (v1, v0) in TABLE.items():
    assert abs(hermite_ground(n, 1, 1) - v1) < 1e-11 and abs(hermite_ground(n, 0, 1) - v0) < 1e-11
REF0, REF1 = hermite_ground(100, 0, 1), hermite_ground(100, 1, 1)
assert abs(REF0 - 1.0603620905) < 1e-10
NS = list(range(2, 41))
V0 = [hermite_ground(n, 0, 1) for n in NS]
V1 = [hermite_ground(n, 1, 1) for n in NS]
assert all(V0[i + 1] <= V0[i] + 1e-13 for i in range(len(NS) - 1))
assert all(V1[i + 1] <= V1[i] + 1e-13 for i in range(len(NS) - 1))
assert abs(V0[0] - 1.25) < 1e-13 and NS[2] == 4 and V0[2] < 1.073


def logerr(vals, ref):
    return [(n, math.log10(v - ref)) for n, v in zip(NS, vals) if v - ref > 1e-14]


E0, E1 = logerr(V0, REF0), logerr(V1, REF1)


def Y(v):
    return 1000 * (v - 1.058)


assert 0 < Y(REF0) and Y(V0[2]) < 15

ALT = ("Two panels against n. Left: for n from 4 to 40, dots that fall from 1.071 towards a dashed level at "
       "1.0604, in equal pairs, since odd basis functions do not change the ground state. Right: the two errors "
       "on a log scale, falling in steps at about the same rate, from about 1e-2 at n = 4 to about 1e-10 at n = 40.")


@figure("n12-krel-x4", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def x4(a, b):
    # Panel (a) is drawn in the units 1000 (v - 1.058), so that the axis arrows have a normal length.
    a.axes(0, 40, 0, 15, xlabel="n", ylabel="", xticks=[10, 20, 30, 40], yticks=[2, 7, 12],
           yticklabels=["1.060", "1.065", "1.070"])
    a.segment((0, Y(REF0)), (40, Y(REF0)), color="series2", width=0.6, dash="dashed")
    for n, v in zip(NS[2:], V0[2:]):
        a.point((n, Y(v)), color="series1", r=1.2)
    b.axes(0, 40, -15, 0, xlabel="n", ylabel="\\log_{10} \\text{error}", xticks=[10, 20, 30, 40],
           yticks=[-12, -8, -4, 0], origin=(0, -15))
    b.curve(E0, color="series1", width=0.8)
    b.curve(E1, color="series3", width=0.8)
    b.label(E0[-1], "x^4", pos="above left", size="scriptsize", color="series1")
    b.label(E1[len(E1) // 2], "x^2 + x^4", pos="below left", size="scriptsize", color="series3")
    a.caption = r"$-\tfrac{d^2}{dx^2} + x^4$"
    b.caption = r"the errors"
