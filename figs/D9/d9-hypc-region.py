"""D9, Chapter 6, fig:hypc-region. For fixed rho, ||T_rho f||_q <= ||f||_p for all f exactly when
rho <= sqrt((p-1)/(q-1)), that is q <= 1 + (p-1)/rho^2. The figure draws the lines q = 1 + (p-1)/rho^2 for
rho = 0.4, 1/sqrt(3), 0.8 and 1 over 1 <= p <= 4, cut at q = 8, and shades the pairs with p <= q under the line of
rho = 1/sqrt(3).

The program checks that (2, 4) and (4/3, 2) lie on the line of 1/sqrt(3), that the lines are ordered, and that
each label point lies on its line.
"""

import math

from mhb.figlib import figure, style

P0, P1, QMAX = 1.0, 4.0, 8.0
RHOS = [(0.4, "0.4", "series3"), (1 / math.sqrt(3), r"1/\sqrt{3}", "series1"), (0.8, "0.8", "series2"),
        (1.0, "1", "ink")]


def line(rho):
    return lambda p: 1 + (p - 1) / rho ** 2


r3 = 1 / math.sqrt(3)
assert abs(line(r3)(2) - 4) < 1e-12 and abs(line(r3)(4 / 3) - 2) < 1e-12
for p in [1.1, 1.5, 2, 3]:
    vals = [line(r)(p) for r, _, _ in RHOS]
    assert all(a > b for a, b in zip(vals, vals[1:]))


def pts(rho):
    pend = min(P1, 1 + (QMAX - 1) * rho ** 2)
    return [(P0 + (pend - P0) * i / 100, line(rho)(P0 + (pend - P0) * i / 100)) for i in range(101)]


PEND = 1 + (QMAX - 1) / 3
SHADE = [(1, 1)] + [(1 + (PEND - 1) * i / 50, 1 + 3 * (PEND - 1) * i / 50) for i in range(51)] + [(P1, QMAX), (P1, P1)]
assert abs(SHADE[51][1] - QMAX) < 1e-12
LAB = {0.4: (1.88, line(0.4)(1.88)), r3: (2.95, line(r3)(2.95)), 0.8: (3.55, line(0.8)(3.55)), 1.0: (3.7, 3.7)}
for r, (p, q) in LAB.items():
    assert abs(q - line(r)(p)) < 1e-12 and q <= QMAX

ALT = ("A plot with p from 1 to 4 across and q from 1 to 8 up. Four straight lines leave the point (1, 1): the "
       "steepest is rho = 0.4, then rho = 1 over the root of 3, then rho = 0.8, and the diagonal q = p is rho = 1. "
       "The wedge between the diagonal and the line of 1 over the root of 3 is shaded. Two dots mark the points "
       "(2, 4) and (4/3, 2) on that line.")


@figure("d9-hypc-region", size=(3.6, 2.8), aspect="auto", alt=ALT)
def region(c):
    c.region(SHADE, color="series1", k=style.REGION)
    c.axes(1, P1, 1, QMAX, xlabel="p", ylabel="q", xticks=[1, 2, 3, 4], yticks=[1, 2, 4, 6, 8], over=0.25,
           origin=(1, 1), zero="")
    for r, name, col in RHOS:
        c.curve(pts(r), color=col, width=style.CURVE)
        p, q = LAB[r]
        c.label((p, q), r"\rho = " + name, pos="left" if r < 0.5 else "above left", size="footnotesize", halo=True)
    c.point((2, 4), label="(2, 4)", pos="right", size="footnotesize")
    c.label((4 / 3, 2), r"(\tfrac43, 2)", pos="right", gap=4.0, size="footnotesize", halo=True)
    c.point((4 / 3, 2))
