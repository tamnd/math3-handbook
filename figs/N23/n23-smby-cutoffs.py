"""N23, Chapter 3, fig:smby-cutoffs. Four functions phi on [0, 7] with phi(0) = 1 and the limit 0 at infinity.

Abel e^(-t), Riesz max(0, 1 - t)^(1/2), Lambert t/(e^t - 1) and Riemann (sin t / t)^2. The program checks the values near
0 and the bounds that the text needs.
"""

import math

from mhb.figlib import FULL, figure

PHI = {"abel": lambda t: math.exp(-t), "riesz": lambda t: math.sqrt(max(0.0, 1 - t)),
       "lambert": lambda t: t / math.expm1(t) if t else 1.0, "riemann": lambda t: (math.sin(t) / t) ** 2 if t else 1.0}
for _f in PHI.values():
    assert _f(0) == 1 and abs(_f(1e-6) - 1) < 1e-5 and _f(200) < 1e-4
    assert all(0 <= _f(i / 50) <= 1 for i in range(1001))
assert PHI["lambert"](1) > PHI["abel"](1) and PHI["riemann"](math.pi) < 1e-30

ALT = ("Four curves start at the height 1. The curve of Riesz falls to 0 at t = 1 with a vertical tangent and stays 0. The "
       "curve of Abel falls fast. The curve of Lambert lies above it and falls more slowly. The curve of Riemann touches "
       "the axis at pi and 2 pi and has small waves between these points.")


@figure("n23-smby-cutoffs", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def cutoffs(c):
    c.axes(0, 7, 0, 1.0, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[0.5, 1],
           yticklabels=[r"\tfrac12", "1"], over=0.09, zero="", origin=(0, 0))
    c.curve([(1 - u * u, u) for u in (i / 60 for i in range(60, -1, -1))] + [(7, 0)], color="ink", width=1.1)
    for name, col in (("abel", "series1"), ("lambert", "series2"), ("riemann", "series3")):
        c.curve([(i / 40, PHI[name](i / 40)) for i in range(281)], color=col, width=1.1)
    c.text((2.9, PHI["lambert"](2.9)), "Lambert", pos="above right", size="scriptsize", color="series2", gap=3)
    c.text((1.35, PHI["riemann"](1.35)), "Riemann", pos="above right", size="scriptsize", color="series3", gap=3)
    c.text((1.45, PHI["abel"](1.45)), "Abel", pos="below left", size="scriptsize", color="series1", gap=3)
    c.text((1.0, 0.04), "Riesz", pos="left", size="scriptsize", color="ink", gap=5)
