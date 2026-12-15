"""P1, Chapter 10, fig:lln-hoeffding-band. One run of 2000 trials with success probability 0.3, with error bars.

The run is drawn with a fixed seed. The tinted band is the running fraction +- (ln(2/0.05) / (2n))^(1/2), the
Hoeffding interval of sec:lln-exponential-bounds at the risk 0.05. The dashed grey curves are the Chebyshev
interval +- (1 / (4 n 0.05))^(1/2) = 2.24 / sqrt(n). Both are drawn from n = 50, and cut to the window [0, 0.65].
The program checks that the Hoeffding interval contains 0.3 for each n >= 50 in this run, and that the Chebyshev
half width is 1.65 times the Hoeffding half width.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N, N0, P = 2000, 50, 0.3
rng = np.random.default_rng(1963)
n = np.arange(1, N + 1)
FRAC = np.cumsum(rng.random(N) < P) / n
HOEF = np.sqrt(math.log(40) / (2 * n))
CHEB = np.sqrt(1 / (4 * n * 0.05))
assert (np.abs(FRAC[N0 - 1:] - P) < HOEF[N0 - 1:]).all()
assert abs(CHEB[0] / HOEF[0] - 1.646) < 1e-3
IDX = np.arange(N0 - 1, N, 5)
LO, HI = 0.0, 0.65

ALT = ("A wiggly curve against n from 50 to 2000 that settles near 0.3, with a tinted band around it that narrows "
       "as n grows and always covers the horizontal line at 0.3. Two dashed grey curves outside the band mark a "
       "wider band.")


@figure("p1-hoeffding-band", size=(FULL, 2.3), aspect="auto", alt=ALT)
def hoeffding_band(a):
    a.axes(0, N, LO, HI, xlabel="n", ylabel="", xticks=[500, 1000, 1500, 2000], yticks=[0.1, 0.3, 0.5],
           origin=(0, 0), zero="0", over=0.03)
    x = IDX + 1
    up = np.clip(FRAC[IDX] + HOEF[IDX], LO, HI)
    dn = np.clip(FRAC[IDX] - HOEF[IDX], LO, HI)
    a.region(list(zip(x, up)) + list(zip(x[::-1], dn[::-1])), color="accent", k=0.85)
    for s in (1, -1):
        a.curve(list(zip(x, np.clip(FRAC[IDX] + s * CHEB[IDX], LO, HI))), color="muted", width=style.VECTOR,
                dash="dashed")
    a.segment((0, P), (N, P), color="ink", width=style.CONSTR)
    a.curve(list(zip(x, FRAC[IDX])), color="accent", width=style.CURVE)
