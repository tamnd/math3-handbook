"""N12, Chapter 6, fig:qfrm-heat-domination. The Dirichlet heat kernel of (0, pi) under the free heat kernel.

p_t(x, y) = (2/pi) sum_k e^(-k^2 t) sin(k x) sin(k y), the kernel of e^(t Delta_D) on (0, pi), and
K_t(x - y) = (4 pi t)^(-1/2) e^(-(x - y)^2 / (4 t)), the kernel of e^(t Delta) on the line, with y = pi/4. The program
checks 0 <= p_t <= K_t on a grid and the masses int_0^pi p_t(x, y) dx = 0.99, 0.79, 0.55 quoted in the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Y = math.pi / 4
TIMES = (0.05, 0.2, 0.5)
KS = np.arange(1, 400)


def p(t, x):
    return float((2 / math.pi) * np.sum(np.exp(-KS * KS * t) * np.sin(KS * x) * np.sin(KS * Y)))


def free(t, x):
    return math.exp(-(x - Y) ** 2 / (4 * t)) / math.sqrt(4 * math.pi * t)


XS = np.linspace(0, math.pi, 2001)
for t, mass in zip(TIMES, (0.99, 0.79, 0.55)):
    ps = np.array([p(t, x) for x in XS])
    fs = np.array([free(t, x) for x in XS])
    assert ps.min() > -1e-12 and np.all(ps <= fs + 1e-12)
    m = (ps.sum() - (ps[0] + ps[-1]) / 2) * (XS[1] - XS[0])
    assert round(m, 2) == mass, (t, m)

TOP = {0.05: 1.4, 0.2: 0.7, 0.5: 0.45}
YT = {0.05: [0.5, 1], 0.2: [0.25, 0.5], 0.5: [0.2, 0.4]}

ALT = ("Three panels for t = 0.05, 0.2 and 0.5, each on the interval from 0 to pi. Each shows a solid bump, the "
       "Dirichlet heat kernel centred at pi/4 and 0 at both ends, and a dashed Gaussian bump centred at pi/4. At "
       "t = 0.05 the two are almost the same tall narrow bump. At the later times the bumps are lower and wider, "
       "and the solid one lies clearly below the dashed one, most of all near the end 0.")


@figure("n12-qfrm-heat-domination", size=(FULL, 2.0), panels=3, aspect="auto", share=False, alt=ALT)
def heat_domination(*cs):
    for c, t in zip(cs, TIMES):
        c.axes(0, math.pi, 0, TOP[t], xlabel="x", ylabel="", xticks=[math.pi / 4, math.pi],
               xticklabels=[r"$\frac{\pi}{4}$", r"$\pi$"], yticks=YT[t], over=0.1)
        c.function(lambda x: free(t, x), 0, math.pi, n=300, color="series2", dash="dashed")
        c.function(lambda x: p(t, x), 0, math.pi, n=300, color="series1")
        c.caption = "$t = %s$" % t
