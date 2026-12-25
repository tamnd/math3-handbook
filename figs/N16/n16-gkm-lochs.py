"""N16, Chapter 6, fig:gkm-lochs. The digits of the continued fraction of pi that n decimals fix.

For each n up to 1000 the program computes the number d_n of the digits that the first n decimals of pi make certain,
with whole numbers, and draws d_n - L n with L = 6 log 2 log 10/pi^2. It asserts d_n = 6, 96 and 968 for n = 10, 100
and 1000, and that the curve falls by more than 9 between n = 426 and n = 440, where the digit 20776 at the place 431
becomes certain only at n = 441.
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
LOCHS = 6 * math.log(2) * math.log(10) / math.pi ** 2
ALL = pi_fraction(N + 20)
KNOWN = [digits(ALL // 10 ** (N + 20 - n), 10 ** n) for n in range(1, N + 1)]
D = [len(k) for k in KNOWN]
F = [d - LOCHS * n for n, d in enumerate(D, 1)]
assert abs(LOCHS - 0.9703) < 5e-5 and (D[9], D[99], D[999]) == (6, 96, 968)
assert D[439] == 430 and D[440] == 431 and KNOWN[440][430] == 20776 and F[425] - F[439] > 9
assert -13 < min(F) and max(F) < 19

ALT = ("A rough curve against n from 0 to 1000 that stays between minus 12 and 18. It crosses the level 0 many times, "
       "and each long fall is a straight line. The fall at the digit 20776, near n = 430, is marked.")


@figure("n16-gkm-lochs", size=(FULL * 0.8, 2.4), aspect="auto", alt=ALT)
def lochs(c):
    c.axes(0, 1050, -15, 20, xlabel="n", ylabel=r"d_n - 0.9703 \, n", xticks=[200, 400, 600, 800, 1000],
           yticks=[-10, 0, 10, 20], origin=(0, -15), over=1.0)
    c.segment((0, 0), (N, 0), color="ink", width=0.5)
    c.polyline([(n, y) for n, y in enumerate(F, 1)], color="accent", width=0.7)
    c.polyline([(n, F[n - 1]) for n in range(426, 441)], color="ink", width=1.6)
    c.segment((441, 2.6), (445, -1.2), color="muted", width=0.5)
    c.label((445, -0.9), "a_{431} = 20776", pos="below", size="scriptsize", gap=3)
