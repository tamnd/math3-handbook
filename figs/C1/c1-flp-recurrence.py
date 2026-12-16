"""C1, Chapter 1, fig:flp-recurrence. The integrals I_n by the recurrence I_n = 1 - n I_(n-1), forwards and backwards.

I_n is the integral of x^n e^(x - 1) over [0, 1], so 1/(n + 2) < I_n < 1/(n + 1) for n >= 1. Forwards the program
starts from I_0 = 1 - 1/e in double precision, as the Go program does; backwards it starts from I_60 = 0 and uses
I_(n-1) = (1 - I_n)/n. The true values come from the backward recurrence in Fraction arithmetic from I_80 = 0, which
is right to more than 100 digits for n <= 25. The program checks that the backward values are right to 2u, that
the forward error divided by n! is constant to 1 percent for n >= 15 (the error is n! times an early error), and that
the forward value is negative at n = 18. The plot shows |I_n| on a scale of powers of ten; the dashed line is the
constant times n!.
"""

import math
from fractions import Fraction as Fr

from _c1 import logaxes
from mhb.figlib import FULL, figure, style

N = 25
fw = [1 - math.exp(-1)]
for n in range(1, N + 1):
    fw.append(1 - n * fw[-1])
J, bw = 0.0, {}
for n in range(60, 0, -1):
    bw[n] = J
    J = (1 - J) / n
bw[0] = J
T, tr = Fr(0), {}
for n in range(80, 0, -1):
    tr[n] = T
    T = (1 - T) / n
tr[0] = T
assert all(abs(bw[n] - tr[n]) <= 2 * 2 ** -53 * tr[n] for n in range(N + 1))
K = [(float(Fr(fw[n]) - tr[n]) / math.factorial(n)) for n in range(15, N + 1)]
assert max(K) / min(K) < 1.01 and fw[18] < 0
CONST = K[-1]

ALT = ("A plot of |I_n| against n from 0 to 25, on a scale of powers of ten. The backward values (accent) fall slowly "
       "from about 0.6 to about 0.04. The forward values (dots) follow them up to n = 15, then leave them and climb "
       "with a dashed curve, the size of n! times a tiny constant, to about 2 times 10^8 at n = 25.")


@figure("c1-flp-recurrence", size=(FULL, 2.1), aspect="auto", alt=ALT)
def recurrence(c):
    logaxes(c, 0, 25.6, -2, 9, xlabel="n", ylabel=r"\lvert I_n \rvert", xticks=[0, 5, 10, 15, 20, 25], xlog=False,
            yticks=[-2, 0, 2, 4, 6, 8], over=0.5)
    c.polyline([(n, math.log10(abs(CONST) * math.factorial(n))) for n in range(17, N + 1)], color="muted",
               width=style.CONSTR, dash="dashed")
    c.polyline([(n, math.log10(bw[n])) for n in range(N + 1)], color="accent", width=style.CURVE)
    for n in range(N + 1):
        c.point((n, math.log10(abs(fw[n]))), r=1.3, color="ink")
    c.label((21, math.log10(bw[21])), r"\text{backward}", pos="above", size="footnotesize", color="accent")
    c.label((22, math.log10(abs(fw[22]))), r"\text{forward}", pos="left", size="footnotesize")
