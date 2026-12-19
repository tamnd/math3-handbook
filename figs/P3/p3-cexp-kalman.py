"""P3, Chapter 9, fig:cexp-kalman. The Kalman filter for the walk X_k = X_{k-1} + W_k, Y_k = X_k + V_k.

The variances are q = 1 and r = 4, and the filter starts from m_0 = 0, p_0 = 1 with X_0 ~ N(0, 1). numpy seed 8 draws
100 steps. Panel (a) draws X_k, the measurements Y_k, the estimate m_k and the band m_k +- 2 sqrt(p_k). Panel (b)
draws p_k for k = 0, ..., 15 from p_0 = 0 and p_0 = 10, and the limit p_inf = (-1 + sqrt 17)/2. The program checks
the two steps of the text and that the filter has a smaller error than the measurements.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Q, R = 1.0, 4.0
PINF = (-1 + math.sqrt(17)) / 2


def kalman(ys, m, p):
    ms, ps = [m], [p]
    for y in ys:
        pm = p + Q
        g = pm / (pm + R)
        m = m + g * (y - m)
        p = (1 - g) * pm
        ms.append(m)
        ps.append(p)
    return ms, ps


ms, ps = kalman([1.3, -0.4], 0.0, 1.0)
assert abs(ms[1] - 0.433333) < 1e-6 and abs(ps[1] - 1.333333) < 1e-6
assert abs(ms[2] - 0.126316) < 1e-6 and abs(ps[2] - 1.473684) < 1e-6
assert abs(PINF - 1.5615528) < 1e-7

rng = np.random.default_rng(8)
K = 100
XS = np.cumsum(np.concatenate([[rng.standard_normal()], rng.normal(0, math.sqrt(Q), K)]))
YS = XS[1:] + rng.normal(0, math.sqrt(R), K)
MS, PS = kalman(YS, 0.0, 1.0)
ERR_Y = math.sqrt(np.mean((YS - XS[1:]) ** 2))
ERR_M = math.sqrt(np.mean((np.array(MS[1:]) - XS[1:]) ** 2))
assert ERR_M < ERR_Y
LO, HI = math.floor(min(YS.min(), XS.min()) - 1), math.ceil(max(YS.max(), XS.max()) + 1)

_, P0 = kalman([0.0] * 15, 0.0, 0.0)
_, P10 = kalman([0.0] * 15, 0.0, 10.0)
assert abs(P0[-1] - PINF) < 1e-4 and abs(P10[-1] - PINF) < 1e-4

ALT = ("Two panels. (a) A wandering thin line for the hidden walk, scattered dots for the noisy measurements, and a "
       "smoother curve for the estimate inside a shaded band that follows the walk. (b) Two sequences of dots, one "
       "rising from 0 and one falling from 10, that meet at a dashed level near 1.56 after a few steps.")


@figure("p3-cexp-kalman", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def kalman_fig(a, b):
    a.axes(0, K, LO, HI, xlabel="k", ylabel="", xticks=[25, 50, 75, 100], origin=(0, LO), over=3, zero="")
    band = [(k, MS[k] + 2 * math.sqrt(PS[k])) for k in range(K + 1)]
    band += [(k, MS[k] - 2 * math.sqrt(PS[k])) for k in range(K, -1, -1)]
    a.region(band, color="series1")
    a.curve([(k, float(XS[k])) for k in range(K + 1)], color="ink", width=0.6)
    for k in range(K):
        a.point((k + 1, float(YS[k])), color="series2", r=0.9)
    a.curve([(k, MS[k]) for k in range(K + 1)], color="series1", width=1.0)
    a.caption = r"the walk, the measurements and $m_k$"
    b.axes(0, 15, 0, 11, xlabel="k", ylabel="", xticks=[5, 10, 15], yticks=[2, 4, 6, 8, 10], over=0.5)
    b.segment((0, PINF), (15, PINF), color="muted", width=0.6, dash="dashed")
    for k in range(16):
        b.point((k, P0[k]), color="series1", r=1.5)
        b.point((k, P10[k]), color="series2", r=1.5)
    b.label((12, PINF), r"p_\infty", pos="above", size="footnotesize", color="muted")
    b.caption = r"the variance $p_k$"
