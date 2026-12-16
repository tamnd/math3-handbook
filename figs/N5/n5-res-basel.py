"""N5, Chapter 6, fig:res-basel.

The partial sums s_N of the series of 1/n^2 for N = 1 to 30, and the limit pi^2/6 = 1.6449. The error pi^2/6 - s_N
is about 1/N: it is 0.0952 for N = 10 and 0.0328 for N = 30.

The method: the program forms the partial sums, checks the two errors and the limit, and checks that N times the
error tends to 1, between 0.95 and 1 for N >= 10.
"""

import cmath
import math

from mhb.figlib import FULL, figure

LIM = math.pi ** 2 / 6
S = [0.0]
for n in range(1, 31):
    S.append(S[-1] + 1 / n ** 2)
assert abs(LIM - 1.6449) < 5e-5
assert abs(LIM - S[10] - 0.0952) < 5e-5 and abs(LIM - S[30] - 0.0328) < 5e-5
for N in range(10, 31):
    assert 0.95 < N * (LIM - S[N]) < 1

ALT = ("Thirty points that rise from 1 at N = 1 towards a horizontal dashed line at height pi^2/6 = 1.645, which "
       "they approach from below; the gap is about 1/N.")


@figure("n5-res-basel", size=(FULL * 0.6, 1.7), aspect="auto", alt=ALT)
def basel(c):
    c.view(-3.5, 33.5, 0.88, 1.75)
    c.axes(0, 31.5, 0.95, 1.7, xlabel="N", ylabel="", xticks=[1, 10, 20, 30], yticks=[1.0, 1.2, 1.4, 1.6],
           yticklabels=["1", "1.2", "1.4", "1.6"], origin=(0, 0.95), zero="")
    c.segment((0, LIM), (31.5, LIM), color="muted", dash="dashed")
    c.label((31.5, LIM), r"\frac{\pi^2}{6}", pos="above left", size="footnotesize")
    for N in range(1, 31):
        c.point((N, S[N]), color="accent", r=1.4)
