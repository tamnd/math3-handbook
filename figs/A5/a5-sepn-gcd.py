"""A5, Chapter 4, fig:sepn-gcd. Euclid's algorithm on f and f' as a staircase of degrees.

Left: f = (x - 1)^3 (x + 1)^2 = x^5 - x^4 - 2x^3 + 2x^2 + x - 1. The remainders of Euclid's algorithm on f and f'
have degrees 5, 4, 3 and then 0 remainder; the last nonzero one is a constant times x^3 - x^2 - x + 1 =
(x - 1)^2 (x + 1). Right: f = x^3 - 2, with degrees 3, 2, 0 and then 0 remainder, so the gcd is 1. The program runs
the algorithm with exact fractions and checks the degrees and the gcd.
"""

from fractions import Fraction

from mhb.figlib import figure, tint


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def mul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def rem(a, b):
    a = [Fraction(c) for c in a]
    while len(a) >= len(b):
        c = a[-1] / b[-1]
        k = len(a) - len(b)
        for i, v in enumerate(b):
            a[i + k] -= c * v
        a = trim(a)
    return a


def deriv(p):
    return trim([i * c for i, c in enumerate(p)][1:])


def euclid(f):
    seq = [trim([Fraction(c) for c in f]), deriv([Fraction(c) for c in f])]
    while seq[-1]:
        seq.append(rem(seq[-2], seq[-1]))
    return seq


F1 = mul(mul(mul([-1, 1], [-1, 1]), [-1, 1]), mul([1, 1], [1, 1]))
assert F1 == [-1, 1, 2, -2, -1, 1]  # coefficients from x^0 up: x^5 - x^4 - 2x^3 + 2x^2 + x - 1
S1 = euclid(F1)
assert [len(p) - 1 for p in S1[:-1]] == [5, 4, 3] and S1[-1] == []
G1 = [c / S1[-2][-1] for c in S1[-2]]
assert G1 == [1, -1, -1, 1]  # x^3 - x^2 - x + 1 = (x - 1)^2 (x + 1)
assert mul(mul([-1, 1], [-1, 1]), [1, 1]) == G1
S2 = euclid([-2, 0, 0, 1])
assert [len(p) - 1 for p in S2[:-1]] == [3, 2, 0] and S2[-1] == []

ALT = ("Two bar charts of degrees. Left, for f equal to (x minus 1) cubed times (x plus 1) squared: bars of height "
       "5, 4 and 3 for f, f prime and the first remainder, which is shaded as the gcd, then a zero remainder. "
       "Right, for x cubed minus 2: bars of height 3, 2 and 0 for f, f prime and the first remainder, shaded as "
       "the gcd 1, then a zero remainder.")

NAMES = ["f", "f'", "r_1", "r_2"]


def stairs(c, degs, top):
    c.segment((-0.5, 0), (3.6, 0), color="ink", width=0.6)
    for k, d in enumerate(degs):
        last = k == len(degs) - 1
        h = max(d, 0.12)
        c.polygon([(k - 0.32, 0), (k + 0.32, 0), (k + 0.32, h), (k - 0.32, h)], color="accent" if last else "ink",
                  width=0.6, fill=tint("accent", 0.6) if last else "white")
        c.label((k, h), str(d), pos="above", size="footnotesize")
        c.label((k, 0), NAMES[k], pos="below")
    k = len(degs)
    c.label((k, 0), "0", pos="above", size="footnotesize", color="muted")
    c.label((k, 0), NAMES[k] + " = 0", pos="below")
    c.view(-0.6, 3.7, -0.7, 5.6)


@figure("a5-sepn-gcd", size=(5.3, 2.2), panels=2, share=True, alt=ALT)
def staircase(a, b):
    stairs(a, [len(p) - 1 for p in S1[:-1]], 5.6)
    stairs(b, [len(p) - 1 for p in S2[:-1]], 3.6)
