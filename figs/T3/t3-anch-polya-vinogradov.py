"""T3, Chapter 4, fig:anch-polya-vinogradov. The partial sums of the Legendre symbol modulo 1009 on two scales.

The program checks that the largest absolute value is 18, first at x = 42, and that sqrt(q) log q = 219.7."""

import math

from _anch import legendre
from mhb.figlib import FULL, figure

Q = 1009
V = legendre(Q)
S = [0]
for n in range(1, Q + 1):
    S.append(S[-1] + V[n % Q])
assert max(map(abs, S)) == 18 and [abs(s) for s in S].index(18) == 42 and S[-1] == 0
ROOT, BOUND = math.sqrt(Q), math.sqrt(Q) * math.log(Q)
assert abs(ROOT - 31.8) < 0.05 and abs(BOUND - 219.7) < 0.05
STEPS = [p for n in range(Q) for p in ((n, S[n]), (n + 1, S[n]))] + [(Q, 0)]
ALT = ("Two panels with the same jagged curve for x from 0 to 1009. Left, with heights from -40 to 40: the curve moves "
       "between -18 and 18, inside two dashed lines at 31.8 and -31.8. Right, with heights from -240 to 240: the curve is "
       "a thin band at the axis, far inside two dotted lines at 219.7 and -219.7.")


@figure("t3-anch-polya-vinogradov", size=(FULL, 2.1), panels=2, aspect="auto", share=False, alt=ALT)
def polya(a, b):
    for c, top, y, dash, name in ((a, 40, ROOT, "dashed", r"\sqrt q"), (b, 240, BOUND, "dotted", r"\sqrt q \log q")):
        c.axes(0, 1090, -top, top, xlabel="x", ylabel="", xticks=[250, 500, 750, 1000], yticks=[-top // 2, top // 2],
               over=top / 20, zero="", bare=("x250", "x500", "x750", "x1000"))
        for x in (250, 500, 750, 1000):
            c.label((x, -top), str(x), pos="below", size="footnotesize")
        c.curve(STEPS, color="series1", width=0.6)
        for s in (-1, 1):
            c.segment((0, s * y), (Q, s * y), color="series2", width=1.0, dash=dash)
        c.label((760, y * 0.8), name, pos="center", size="footnotesize", color="series2")
