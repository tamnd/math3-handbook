"""C1, Chapter 1, fig:flp-summation. The relative error of three ways to add n numbers, in single precision.

The terms are n numbers drawn uniformly from [0, 1] and stored in float32, so that the effects show at moderate n.
Recursive summation (the running sum, which gives every n in one pass), pairwise summation (blocks of at most 8
added from left to right, as in the Go program) and Kahan's compensated summation all work in float32. The exact
sum comes from math.fsum of the same terms. The program checks the bounds of the chapter: the recursive error is at
most gamma_(n-1), the pairwise error at most gamma_(ceil(log2 n) + 7), and the Kahan error at most 3u (2u plus the
last rounding), with u = 2^-24. The dashed lines are the recursive bound (n - 1)u and the level u. The recursive errors grow
like sqrt(n) u with much noise, far under their bound, because the rounding errors of random terms partly cancel.
"""

import math
import random

import numpy as np

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

f32 = np.float32
U = 2.0 ** -24
NMAX = 10 ** 6
rng = random.Random(11)
X = np.array([rng.random() for _ in range(NMAX)], dtype=np.float32)
NS = sorted({int(round(10 ** (k / 4))) for k in range(5, 25)})


def pairwise(x):
    if len(x) <= 8:
        s = f32(0)
        for t in x:
            s = f32(s + t)
        return s
    m = len(x) // 2
    return f32(pairwise(x[:m]) + pairwise(x[m:]))


REC = np.add.accumulate(X, dtype=np.float32)    # sequential: the recursive sum of the first n terms
KAH = {}
s, c = f32(0), f32(0)
want = set(NS)
for i, t in enumerate(X.tolist()):
    y = f32(f32(t) - c)
    tt = f32(s + y)
    c = f32(f32(tt - s) - y)
    s = tt
    if i + 1 in want:
        KAH[i + 1] = float(s)


def gamma(k):
    return k * U / (1 - k * U)


DATA = {"rec": [], "pair": [], "kahan": []}
for n in NS:
    exact = math.fsum(X[:n].tolist())
    er = abs(float(REC[n - 1]) - exact) / exact
    ep = abs(float(pairwise(X[:n])) - exact) / exact
    ek = abs(KAH[n] - exact) / exact
    assert er <= gamma(n - 1) and ep <= gamma(math.ceil(math.log2(n)) + 7) and ek <= 3 * U
    floor = 1e-10
    DATA["rec"].append((math.log10(n), math.log10(max(er, floor))))
    DATA["pair"].append((math.log10(n), math.log10(max(ep, floor))))
    DATA["kahan"].append((math.log10(n), math.log10(max(ek, floor))))
assert max(y for x, y in DATA["rec"] if x >= 5) > math.log10(50 * U)   # recursive summation loses digits

ALT = ("A plot of the relative error against n from 18 to 10^6, both on scales of powers of ten. Recursive summation "
       "(dots) climbs with much noise from about 10^-8 to about 10^-5, far under a dashed line of slope 1, its "
       "bound. Pairwise summation (squares) stays between about 5 times 10^-9 and 10^-7. Kahan's summation (circles) "
       "stays at or below the level u, about 6 times 10^-8, for every n.")


@figure("c1-flp-summation", size=(FULL, 2.3), aspect="auto", alt=ALT)
def summation(c):
    logaxes(c, 1, 6.15, -10, -1, xlabel="n", ylabel="", yticks=[-10, -8, -6, -4, -2], over=0.12)
    c.segment((1, math.log10(9 * U)), (6, math.log10((NMAX - 1) * U)), color="muted", width=style.CONSTR,
              dash="dashed")
    c.segment((1, math.log10(U)), (6.05, math.log10(U)), color="muted", width=style.CONSTR, dash="dashed")
    c.polyline(DATA["rec"], color="ink", width=style.CTRL)
    for p in DATA["rec"]:
        c.point(p, color="ink", r=1.4)
    c.polyline(DATA["pair"], color="ink", width=style.CTRL, dash="dotted")
    for x, y in DATA["pair"]:
        c.polygon([(x - 0.035, y - 0.12), (x + 0.035, y - 0.12), (x + 0.035, y + 0.12), (x - 0.035, y + 0.12)],
                  fill="white", color="ink", width=0.5)
    c.polyline(DATA["kahan"], color="accent", width=style.CTRL)
    for p in DATA["kahan"]:
        c.point(p, color="accent", hollow=True, r=1.6)
    c.label((6.0, DATA["rec"][-1][1]), r"\text{recursive}", pos="left", size="footnotesize")
    c.label((5.75, -7.05), r"\text{pairwise}", pos="above", size="footnotesize")
    c.label((5.0, -9.2), r"\text{Kahan}", pos="right", size="footnotesize", color="accent")
    c.label((1.0, math.log10(U)), "u", pos="above right", size="footnotesize", color="muted")
