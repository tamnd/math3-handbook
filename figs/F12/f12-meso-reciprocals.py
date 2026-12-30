"""F12, Chapter 2, fig:meso-reciprocals. The regular numbers n = 2^a 3^b 5^c from 1 to 60, each with a bar whose
height is the number of sexagesimal places of 1/n, k = max(ceil(a/2), b, c). Each k is checked against the places
that exact division by n gives."""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def exponents(n):
    e = []
    for p in (2, 3, 5):
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        e.append(k)
    return e, n


def places(n):
    """The least j with 60^j / n an integer, found by trying j = 0, 1, 2, ..."""
    j = 0
    while Fraction(60 ** j, n).denominator != 1:
        j += 1
    return j


REGULAR = []
for n in range(1, 61):
    (a, b, c), rest = exponents(n)
    if rest == 1:
        k = max(math.ceil(a / 2), b, c)
        assert k == places(n)
        REGULAR.append((n, k))
assert len(REGULAR) == 26 and len([n for n, _ in REGULAR if n >= 2]) == 25
assert dict(REGULAR)[27] == 3 and dict(REGULAR)[16] == 2 and dict(REGULAR)[60] == 1
assert Fraction(60 ** 3 - 1, 7) == 30857 and math.isclose(30857 / (60 ** 3 - 1), 1 / 7)

ALT = ("A bar chart over the integers from 1 to 60. A bar stands at each of the 26 regular numbers, 1, 2, 3, 4, 5, "
       "6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25, 27, 30, 32, 36, 40, 45, 48, 50, 54 and 60. Its height is the number "
       "of sexagesimal places of the reciprocal: 0 for 1; 3 for 27, 32 and 54; 2 for 8, 9, 16, 18, 24, 25, 36, 40, "
       "45, 48 and 50; 1 for the others. The non-regular numbers, such as 7, 11 and 13, have no bar.")


@figure("f12-meso-reciprocals", size=(4.25, 1.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 61, 0, 3.3, xlabel="n", ylabel="k", xticks=[10, 20, 30, 40, 50, 60], yticks=[1, 2, 3])
    for n, k in REGULAR:
        if k == 0:
            c.point((n, 0), color="accent")
        else:
            c.segment((n, 0), (n, k), color="accent", width=2.2)
    for n in (27, 32, 54):
        c.label((n, 3), str(n), pos="above", size="footnotesize")
