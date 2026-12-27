"""N24, Chapter 7, fig:siec-crack. The opening of a crack under a constant pressure, and the stress in front of its tip.

The opening is a multiple of sqrt(1 - x^2), and the stress is p (x/sqrt(x^2 - 1) - 1). The program checks the stress with
the integral of delta'(t)/(t - x) over the nodes of Chebyshev.
"""

import math

from mhb.figlib import FULL, figure, tint


def stress(x):
    return x / math.sqrt(x * x - 1) - 1


def first_term(x):
    return 1 / math.sqrt(2 * (x - 1))


for _x in (1.01, 1.1, 1.5, 2.0):                             # delta' = -t/sqrt(1 - t^2) for p = kappa = 1
    _n = 2000
    _v = sum(-math.cos(math.pi * (i + 0.5) / _n) / (math.cos(math.pi * (i + 0.5) / _n) - _x) for i in range(_n)) / _n
    assert abs(_v - stress(_x)) < 1e-9
for _x, _s, _f in ((1.01, 6.1240, 7.0711), (1.1, 1.4004, 2.2361), (1.5, 0.3416, 1.0), (2.0, 0.1547, 0.7071)):
    assert abs(stress(_x) - _s) < 6e-5 and abs(first_term(_x) - _f) < 6e-5

ALT = ("Two panels. Left, a shaded plate with a white opening in the form of a flat ellipse from -1 to 1. Small arrows inside "
       "push the two faces apart. Right, two falling curves for x from 1 to 3. Both go to infinity at x = 1. The dashed curve "
       "of the first term lies above the curve of the stress.")


@figure("n24-siec-crack", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def crack(left, right):
    a = 0.3
    left.region([(-1.7, -1), (1.7, -1), (1.7, 1), (-1.7, 1)], color="series1", k=0.85)
    ell = [(math.cos(t), a * math.sin(t)) for t in (2 * math.pi * i / 160 for i in range(160))]
    left.polygon(ell, fill="white", color="ink", width=1.2)
    for x in (-0.6, -0.3, 0, 0.3, 0.6):
        y = a * math.sqrt(1 - x * x)
        for s in (1, -1):
            left.arrow((x, 0.02 * s), (x, s * (y - 0.03)), color="series2", width=0.8)
    left.label((0.6, a * 0.8), r"\frac{\delta(x)}{2}", pos="above right", size="footnotesize", gap=3)
    left.label((-0.6, -a * 0.8), "p", pos="below left", size="footnotesize", color="series2", gap=3)
    left.label((-1, 0), "-1", pos="left", size="footnotesize", gap=3)
    left.label((1, 0), "1", pos="right", size="footnotesize", gap=3)
    m, x1 = 3.0, 3.0
    right.axes(0.8, x1, 0, m, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2], origin=(0.8, 0), over=0.1, zero="")
    right.construction((1, 0), (1, m), dash="dashed")
    q = (m + 1) / math.sqrt((m + 1) ** 2 - 1)
    assert abs(stress(q) - m) < 1e-9
    right.function(stress, q, x1, n=500, color="series1", width=1.4)
    right.function(first_term, 1 + 1 / (2 * m * m), x1, n=500, color="series2", width=1.1, dash="dashed")
    right.label((1.75, 0.5), r"\frac{\sigma(x)}{p}", pos="center", size="footnotesize", color="series1")
    right.label((1.6, first_term(1.6)), r"\frac{1}{\sqrt{2(x - 1)}}", pos="above right", size="footnotesize", color="series2",
                gap=4)
