"""C3, Chapter 2, fig:bks-dot-error. The error of an inner product in single precision against its length n.

The program draws x and y with 10^6 entries from the uniform distribution on [0, 1] (numpy, seed 1) in single
precision, forms the products in single precision and adds them from left to right in single precision (numpy
cumsum on float32 adds in order), as fpa.Dot32 does. The exact inner products of the first n entries come from
math.fsum of the products in double, which are exact since a product of two 24-bit numbers has 48 bits. The
program also adds the same products by pairs (numpy sum). It checks that the relative error of the sum from left
to right stays below gamma_n with u = 2^-24, that it lies between sqrt(n) u / 100 and 10 sqrt(n) u for n >= 10^4,
and that the pairwise sum stays below 2u for every n."""

import math

import numpy as np

from _c3 import logaxes
from mhb.figlib import WIDE, figure

U = 2.0 ** -24
NMAX = 10 ** 6
rng = np.random.default_rng(1)
X = rng.random(NMAX).astype(np.float32)
Y = rng.random(NMAX).astype(np.float32)
P32 = X * Y
P64 = X.astype(np.float64) * Y.astype(np.float64)
S = np.cumsum(P32, dtype=np.float32)
NS = sorted({int(round(10 ** (k / 4))) for k in range(4, 25)})
REC, PAIR = [], []
for n in NS:
    exact = math.fsum(P64[:n].tolist())
    REC.append(abs(float(S[n - 1]) - exact) / exact)
    PAIR.append(abs(float(np.sum(P32[:n], dtype=np.float32)) - exact) / exact)
for n, e, p in zip(NS, REC, PAIR):
    assert e <= n * U / (1 - n * U), (n, e)
    assert 0.01 * math.sqrt(n) * U < e < 10 * math.sqrt(n) * U or n < 10 ** 4, (n, e)
    assert p <= 2 * U, (n, p)
FLOOR = -9


def L(v):
    return max(math.log10(v), FLOOR) if v > 0 else FLOOR


ALT = ("A plot on scales of powers of ten of the relative error of an inner product in single precision against its "
       "length n from 10 to 10^6. The dashed line n u rises from about 6 times 10^-7 to 6 times 10^-2. The dotted "
       "line square root of n times u rises from about 2 times 10^-7 to 6 times 10^-5. The errors of the sum from "
       "left to right (accent dots) lie mostly below the dotted line, a little above it near n = 10^6, and far below "
       "the dashed line. The errors of the sum by pairs (grey circles) stay below 10^-7.")


@figure("c3-bks-dot-error", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def dot_error(c):
    logaxes(c, 1, 6.2, FLOOR, -1, xlabel="n", ylabel="error", xticks=[1, 2, 3, 4, 5, 6], yticks=[-9, -7, -5, -3, -1])
    ln = [math.log10(n) for n in NS]
    c.curve([(1, math.log10(10 * U)), (6, math.log10(1e6 * U))], color="ink", width=0.6, dash="dashed")
    c.curve([(1, math.log10(math.sqrt(10) * U)), (6, math.log10(1e3 * U))], color="ink", width=0.6, dash="dotted")
    for x, e, p in zip(ln, REC, PAIR):
        c.point((x, L(e)), r=1.7, color="accent")
        c.point((x, L(p)), r=1.9, color="muted", hollow=True)
    c.label((5.2, math.log10(10 ** 5.2 * U)), "n u", pos="above left", size="footnotesize", gap=4)
    c.label((5.6, math.log10(10 ** 2.8 * U)), r"\sqrt{n}\, u", pos="above left", size="footnotesize", gap=6)
    c.text((1.3, -8.6), "by pairs", pos="right", size="footnotesize", color="muted")
    c.text((4.6, -6.0), "left to right", pos="below right", size="footnotesize", color="accent", gap=6)
