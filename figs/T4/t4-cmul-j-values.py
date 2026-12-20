"""T4, Chapter 10, fig:cmul-j-values.

The values |j((1 + sqrt(-d))/2)| for the seven odd d = 7, 11, 19, 27, 43, 67, 163 with h(-d) = 1 (dots), on a
log scale against sqrt(d), with the curve e^(pi sqrt(d)) (solid). The j-values are -15^3, -32^3, -96^3,
-3 * 160^3, -960^3, -5280^3 and -640320^3, all negative. The ratio |j|/e^(pi sqrt(d)) is about 0.83 for d = 7 and
differs from 1 by less than 1e-14 for d = 163.

The method: the program computes e^(pi sqrt(d)) in decimal arithmetic at 50 digits (pi by Machin's formula),
checks that |j| + 744 is within 0.25 of it for d >= 19 as the q-expansion predicts, and checks the two ratios.
"""

import math
from decimal import Decimal, getcontext

from mhb.figlib import FULL, figure

getcontext().prec = 50


def arctan_inv(n):
    """arctan(1/n) by its series."""
    x, s, k, t = Decimal(1) / n, Decimal(0), 0, Decimal(1) / n
    while t != 0:
        s += t / (2 * k + 1) if k % 2 == 0 else -t / (2 * k + 1)
        t /= n * n
        k += 1
    return s


PI = 16 * arctan_inv(5) - 4 * arctan_inv(239)
assert str(PI).startswith("3.14159265358979323846264338327950288")

J = {7: -15 ** 3, 11: -32 ** 3, 19: -96 ** 3, 27: -3 * 160 ** 3, 43: -960 ** 3, 67: -5280 ** 3,
     163: -640320 ** 3}
E = {d: (PI * Decimal(d).sqrt()).exp() for d in J}
RATIO = {d: Decimal(-J[d]) / E[d] for d in J}
assert all(j < 0 for j in J.values())
assert abs(float(RATIO[7]) - 0.83) < 0.005
assert abs(RATIO[163] - 1) < Decimal("1e-14")
assert all(abs(E[d] - (744 - J[d])) < Decimal("0.25") for d in J if d >= 19)
assert abs(E[163] - (744 - J[163])) < Decimal("1e-12")
LOG = {d: math.log10(-J[d]) for d in J}

ALT = ("Seven dots on a log scale against sqrt(d), for d = 7, 11, 19, 27, 43, 67 and 163, rising from about "
       "10^3.5 to about 10^17.4. A solid line, the curve e^(pi sqrt(d)), runs through them; the first dot sits a "
       "little below it and the rest lie on it.")


@figure("t4-cmul-j-values", size=(FULL, 2.6), aspect="auto", alt=ALT)
def j_values(c):
    k = math.pi / math.log(10)
    c.view(1.0, 14.6, -1.8, 20.0)
    c.axes(2, 13.6, 0, 18.5, xlabel=r"\sqrt{d}", ylabel="", xticks=(2, 4, 6, 8, 10, 12),
           yticks=(0, 5, 10, 15), yticklabels=("10^{0}", "10^{5}", "10^{10}", "10^{15}"), origin=(2, 0),
           zero="", over=0.4)
    c.function(lambda x: k * x, 2.2, 13.4, color="series1")
    for d in J:
        p = (math.sqrt(d), LOG[d])
        c.point(p, color="series2")
        c.label(p, str(d), pos="below right", size="small")
    c.label((13.4, k * 13.4), r"e^{\pi\sqrt{d}}", pos="above left")
