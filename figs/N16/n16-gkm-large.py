"""N16, Chapter 6, fig:gkm-large. The largest of the first n digits of pi on two logarithmic scales.

The digits come from 1100 decimals of pi with whole numbers. The program asserts that the largest digit changes at
n = 2, 4, 307 and 431, with the values 7, 15, 292, 436 and 20776, and that the unit n/log 2 at n = 431 is 622.
"""

import math

from mhb.figlib import FULL, figure


def pi_fraction(n):
    """The first n decimals of pi after the point, by the formula of Machin with a guard of 20 decimals."""
    one = 10 ** (n + 20)

    def arc_cot(k):
        total = term = one // k
        j, sign = 1, -1
        while term:
            term //= k * k
            total += sign * (term // (2 * j + 1))
            j, sign = j + 1, -sign
        return total

    return 4 * (4 * arc_cot(5) - arc_cot(239)) // 10 ** 20 - 3 * 10 ** n


def digits(a, d):
    """The continued fraction digits that all irrational x with a/d < x < (a + 1)/d have in common."""
    u, v, w, z, out = a, d, a + 1, d, []
    while u > 0:
        k = z // w
        if (v - 1) // u != k:
            break
        out.append(k)
        u, v, w, z = z - k * w, w, v - k * u, u
    return out


N = 1000
DIGITS = digits(pi_fraction(1100), 10 ** 1100)[:N]
STEPS, top = [], 0
for place, a in enumerate(DIGITS, 1):
    if a > top:
        top = a
        STEPS.append((place, a))
assert STEPS == [(1, 7), (2, 15), (4, 292), (307, 436), (431, 20776)]
assert abs(431 / math.log(2) - 622) < 0.5
CURVE = []
for (n, a), (m, _) in zip(STEPS, STEPS[1:] + [(N, 0)]):
    CURVE += [(math.log10(n), math.log10(a)), (math.log10(m), math.log10(a))]

ALT = ("A graph with two logarithmic scales, n from 1 to 1000 and the largest digit from 1 to 100000. A step curve "
       "rises from 7 to 15, then to 292 at n = 4, to 436 at n = 307 and to 20776 at n = 431. A straight line for "
       "n over log 2 is below the steps for most n.")


@figure("n16-gkm-large", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def large(c):
    for y in range(0, 6):
        c.segment((0, y), (3, y), color="light", width=0.4)
        c.label((0, y), "1" if y == 0 else "10" if y == 1 else f"10^{y}", pos="left", size="scriptsize", gap=4)
    c.segment((0, 0), (0, 5), color="ink", width=0.5)
    c.arrow((0, 0), (3.15, 0), color="ink", width=0.5)
    c.label((3.15, 0), "n", pos="right", size="footnotesize")
    for x, name in enumerate(("1", "10", "100", "1000")):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), name, pos="below", size="scriptsize", gap=4)
    shift = -math.log10(math.log(2))
    c.segment((0, shift), (3, 3 + shift), color="ink", width=0.9)
    c.polyline(CURVE, color="accent", width=1.3)
    c.label((1.5, 1.5 + shift), r"\tfrac{n}{\log 2}", pos="below right", size="footnotesize")
    c.label((1.5, math.log10(292)), "292", pos="above", size="scriptsize")
    c.label((math.log10(431), math.log10(20776)), "20776", pos="left", size="scriptsize", gap=4)
