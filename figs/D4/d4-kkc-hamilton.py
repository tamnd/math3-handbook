"""D4, Chapter 12, fig:kkc-hamilton. The upper bound of Theorem kkc-hamilton for the critical probability of a
Hamilton cycle in G(n, p), against the limit form of the true value, both times n, on logarithmic axes.

The method: the bound is n p = 32 e n (floor(log2 n) + 1) / (n - 1), from the Park-Pham theorem with the spread
tau = 2e/(n - 1) of the uniform Hamilton cycle. The limit form is n p_c = ln n + ln ln n - ln ln 2, the value at which
the limit e^(-e^(-c)) of Section 4.7 equals 1/2. The lower curve is ln n, from the isolated vertices. The program
evaluates the three curves at the integers n = round(10^x) for x on a grid of step 0.01 from 1 to 6, plots their
base-10 logarithms, and checks the values of the caption.
"""

import math

from mhb.figlib import WIDE, figure


def bound(n):
    return 32 * math.e * n * (n.bit_length()) / (n - 1)


def limit(n):
    return math.log(n) + math.log(math.log(n)) - math.log(math.log(2))


def lower(n):
    return math.log(n)


assert all((n.bit_length()) == math.floor(math.log2(n)) + 1 for n in (10, 100, 1000, 10 ** 6))
assert f"{bound(100):.0f}" == "615" and f"{limit(100):.2f}" == "6.50"
assert f"{bound(10 ** 6):.0f}" == "1740" and f"{limit(10 ** 6):.1f}" == "16.8"
NS = sorted({round(10 ** (1 + k / 100)) for k in range(501)})
assert all(lower(n) < limit(n) < bound(n) for n in NS)

ALT = ("Logarithmic axes: n from 10 to a million, and n p from 1 to 10000. The upper curve, the bound of the theorem, "
       "rises in steps from about 390 to about 1700. The dashed curve, the true value, rises from about 3.5 to "
       "about 17. The lowest curve, ln n, rises from 2.3 to 13.8.")


@figure("d4-kkc-hamilton", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def ham(c):
    c.axes(1, 6.1, 0, 4, xlabel="n", ylabel="n p", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 1, 2, 3, 4],
           xticklabels=["10", "10^2", "10^3", "10^4", "10^5", "10^6"],
           yticklabels=["1", "10", "10^2", "10^3", "10^4"], origin=(1, 0), zero="", over=0.15)
    c.curve([(math.log10(n), math.log10(bound(n))) for n in NS], color="series1")
    c.curve([(math.log10(n), math.log10(limit(n))) for n in NS], color="series2", dash="dashed")
    c.curve([(math.log10(n), math.log10(lower(n))) for n in NS], color="series3")
    c.label((3.4, math.log10(bound(3162)) + 0.12), r"32 e n (\lfloor \log_2 n \rfloor + 1)/(n - 1)", pos="above",
            size="footnotesize", color="series1")
    c.label((4.5, math.log10(limit(31623))), r"\ln n + \ln \ln n - \ln \ln 2", pos="above", size="footnotesize",
            color="series2")
    c.label((4.5, math.log10(lower(31623))), r"\ln n", pos="below", size="footnotesize", color="series3")
