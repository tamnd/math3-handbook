"""C6, Chapter 1, fig:ltis-delay. A slow envelope on a carrier before and after a filter with the group delay 9.

The input is x[n] = exp(-(n/40)^2/2) exp(i omega0 n) with omega0 = 2 pi/10, and the filter is the recursion
y[n] = 0.9 exp(i omega0) y[n-1] + 0.1 x[n], whose response is 0.1 (0.9 exp(i omega0))^n. At omega0 its gain is 1 and
stationary, its phase is 0 and its group delay is 9. The program checks that y[n] is within 0.026 of the input
envelope moved by 9 samples on the same carrier, and that the bound of prop:ltis-group-delay is 252/3200 = 0.0788."""

import cmath
import math

from mhb.figlib import FULL, figure

from _ltis import Ax

W0 = 2 * math.pi / 10
FROM, TO = -400, 160


def env(t):
    return math.exp(-((t / 40) ** 2) / 2)


Y, y = {}, 0.0
for n in range(FROM, TO + 1):
    y = 0.9 * cmath.exp(1j * W0) * y + 0.1 * env(n) * cmath.exp(1j * W0 * n)
    Y[n] = y
ERR = max(abs(Y[n] - env(n - 9) * cmath.exp(1j * W0 * n)) for n in Y)
SQ = sum(k * k * 0.1 * 0.9**k for k in range(2000))
assert abs(SQ - 171) < 1e-6 and abs(ERR - 0.026) < 5e-4 and ERR < (SQ + 81) / 3200

ALT = ("Two plots, one above the other, of 201 samples of a tone with a period of ten samples inside a bell-shaped "
       "envelope. In the input the envelope is highest at 0. In the output it has almost the same height and is "
       "highest at 9, while the peaks of the tone inside it stay at the multiples of ten.")


@figure("c6-ltis-delay", size=(FULL, 2.7), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def delay(cs):
    for c, d, value, cap in ((cs[0], 0, lambda n: env(n) * math.cos(W0 * n), "the input"),
                             (cs[1], 9, lambda n: Y[n].real, "the output")):
        c.view(-0.12, 5.12, -0.05, 1.17)
        ax = Ax(c, (-90, 100), (-1.05, 1.05), 4.8, 1.0, bare=True, xlabel="n",
                xticks=[(k, "") for k in range(-80, 100, 20)])
        for s in (1, -1):
            ax.curve([(t, s * env(t - d)) for t in range(-90, 101)], color="muted", width=0.7, dash="dashed")
        ax.curve([(n, value(n)) for n in range(-90, 101)], color="accent", width=0.6)
        for n in range(-90, 101):
            c.point(ax(n, value(n)), color="accent", r=0.7)
        c.segment(ax(d, -1.02), ax(d, 1.02), color="ink", width=0.6, dash="dotted")
        c.label(ax(d, 1.02), str(d), pos="above", size="scriptsize", gap=2)
        for t in (-80, 80):
            c.label(ax(t, 0), str(t), pos="below", size="scriptsize", gap=7)
        c.caption = cap
