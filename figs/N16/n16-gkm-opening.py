"""N16, Chapter 6, fig:gkm-opening. The shares of the digits 1 to 10 of pi and the law of Gauss.

The program computes 1100 decimals of pi and the digits of the continued fraction that they fix, with whole numbers.
It asserts the first digits, the shares 0.413 and 0.178 among the first 1000 digits, and that each share of a digit
from 1 to 10 is within 0.02 of log2(1 + 1/(k(k + 2))).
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


DIGITS = digits(pi_fraction(1100), 10 ** 1100)[:1000]
assert len(DIGITS) == 1000 and DIGITS[:7] == [7, 15, 1, 292, 1, 1, 1]
SHARE = [DIGITS.count(k) / 1000 for k in range(1, 11)]
LAW = [math.log2(1 + 1 / (k * (k + 2))) for k in range(1, 11)]
assert abs(SHARE[0] - 0.413) < 1e-9 and abs(SHARE[1] - 0.178) < 1e-9
assert all(abs(s - c) < 0.02 for s, c in zip(SHARE, LAW))

ALT = ("A bar chart of the shares of the digits 1 to 10. The bars fall from 0.413 for the digit 1 and 0.178 for the "
       "digit 2 to about 0.01 for the digit 10. A dot for the law of Gauss is near the top of each bar.")


@figure("n16-gkm-opening", size=(FULL * 0.8, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0.3, 10.7, 0, 0.46, xlabel="k", ylabel="", xticks=list(range(1, 11)), yticks=[0.1, 0.2, 0.3, 0.4],
           origin=(0.3, 0.0), over=0.0)
    for k, s in enumerate(SHARE, 1):
        c.region([(k - 0.33, 0), (k + 0.33, 0), (k + 0.33, s), (k - 0.33, s)], color="light", k=0.2, edge="muted",
                 width=0.4)
    for k, p in enumerate(LAW, 1):
        c.point((k, p), color="accent", r=2.0)
    c.region([(6.0, 0.345), (6.5, 0.345), (6.5, 0.375), (6.0, 0.375)], color="light", k=0.2, edge="muted", width=0.4)
    c.text((6.6, 0.36), r"digits of $\pi$", pos="right", size="footnotesize")
    c.point((6.25, 0.29), color="accent", r=2.0)
    c.text((6.6, 0.29), "law of Gauss", pos="right", size="footnotesize")
