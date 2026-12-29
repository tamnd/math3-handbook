"""P6, Chapter 11, fig:bsm-greeks. The delta and the gamma of a call.

(a) The delta Phi(d_1) of the call with the strike 100, the rate 0.05 and the volatility 0.2 against the stock price
from 60 to 140, for the times 1 (solid) and 0.1 (dashed) to maturity. (b) The gamma phi(d_1)/(S sigma sqrt tau) for
the same times. The program checks the values 0.6368 and 0.01876 at S = 100 and tau = 1, and the peaks of the gamma.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bsm import K, R, SIGMA, delta, gamma

S = np.linspace(60, 140, 321)
TAUS = (1.0, 0.1)
D = {tau: delta(S, K, tau, R, SIGMA) for tau in TAUS}
G = {tau: gamma(S, K, tau, R, SIGMA) for tau in TAUS}

assert abs(float(delta(100.0, K, 1.0, R, SIGMA)) - 0.6368) < 5e-5
assert abs(float(gamma(100.0, K, 1.0, R, SIGMA)) - 0.01876) < 5e-6
assert abs(G[1.0].max() - 0.0218) < 1e-4 and abs(G[0.1].max() - 0.0636) < 1e-4 and G[0.1].max() < 0.07
assert 88 < S[G[1.0].argmax()] < 91 and 98 < S[G[0.1].argmax()] < 100

ALT = ("Two panels over the stock price from 60 to 140. The first one shows two S-shaped curves that rise from near 0 "
       "to near 1; the dashed one is steeper and crosses one half near 100. The second one shows two bumps: a low "
       "wide solid bump with its top of about 0.022 near 90, and a narrow dashed bump about three times higher with "
       "its top near 99.")


def pts(y, digits):
    return [(round(float(x), 3), round(float(v), digits)) for x, v in zip(S, y)]


@figure("p6-bsm-greeks", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def greeks(a, b):
    a.axes(60, 146, 0, 1.05, xlabel="S", ylabel="", xticks=[60, 100, 140], yticks=[0.5, 1], over=0.06, origin=(60, 0),
           zero="")
    b.axes(60, 146, 0, 0.068, xlabel="S", ylabel="", xticks=[60, 100, 140], yticks=[0.02, 0.04, 0.06], over=0.004,
           origin=(60, 0), zero="")
    for tau, dash in ((1.0, "solid"), (0.1, "dashed")):
        color = "series1" if tau == 1.0 else "series2"
        a.curve(pts(D[tau], 5), color=color, width=1.0, dash=dash)
        b.curve(pts(G[tau], 6), color=color, width=1.0, dash=dash)
