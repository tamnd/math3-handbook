"""N13, Chapter 5, fig:hlp-lacunary. Partial sums at powers of 2 of a function with a logarithmic pole.

f(x) = -log |2 sin pi x| has the Fourier series sum cos(2 pi k x) / k. The program checks the values of S_4, S_16 and S_64
at 0, which are partial sums of the harmonic series, and checks that at x = 0.3 the distances to f decrease.
"""

import numpy as np

from mhb.figlib import FULL, figure


def f(x):
    return -np.log(np.abs(2 * np.sin(np.pi * x)))


def S(N, x):
    return sum(np.cos(2 * np.pi * k * x) / k for k in range(1, N + 1))


ORDERS = (4, 16, 64)
for N, v in zip(ORDERS, (2.0833, 3.3807, 4.7439)):
    assert abs(S(N, 0.0) - v) < 5e-5
D = [abs(S(N, 0.3) - f(0.3)) for N in ORDERS]
assert D[0] > D[1] > D[2] and D[2] < 0.01

ALT = ("Three panels over [-1/2, 1/2]. A dashed curve with a pole at 0 is the same in all of them. The partial sums of the orders "
       "4, 16 and 64 wave about it and follow it closer to 0 from panel to panel. Their peaks at 0 have the "
       "heights 2.1, 3.4 and 4.7.")


@figure("n13-hlp-lacunary", size=(FULL * 0.95, 2.3), panels=3, share=False, aspect="auto", alt=ALT)
def lacunary(*panels):
    lo = float(np.exp(-5.2) / (2 * np.pi))
    xs = np.unique(np.concatenate([np.linspace(-0.5, 0.5, 401), np.linspace(-0.05, 0.05, 201)]))
    for c, N in zip(panels, ORDERS):
        c.axes(-0.5, 0.5, -1, 5.4, xlabel="x", ylabel="", xticks=[-0.5, 0, 0.5], xticklabels=[r"-\frac12", "0", r"\frac12"],
               yticks=[1, 3, 5], origin=(-0.5, -1), zero="", over=0.05)
        for sign in (-1, 1):
            c.path([(sign * t, float(f(t))) for t in np.geomspace(lo, 0.5, 120)], color="muted", width=0.9, dash="dashed")
        c.path(list(zip(xs.tolist(), S(N, xs).tolist())), color="accent", width=1.0)
        c.point((0, float(S(N, 0.0))), color="accent", r=1.5)
        c.caption = rf"$S_{{{N}}} f$"
