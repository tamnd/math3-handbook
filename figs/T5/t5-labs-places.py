"""T5, Chapter 1, fig:labs-places. The places of F_2(t) of degree at most 3, with the degree as the height.

The irreducible polynomials are found by trial division. A place of degree d stands for d points over an algebraic
closure. The program checks the number 2^n = sum of d N_d over the divisors d of n, for n up to 3, where N_d counts the
irreducible polynomials of degree d.
"""

from mhb.figlib import FULL, figure


def mod(a, b):
    """The remainder of polynomials over F_2, written as bits."""
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


IRR = {d: [p for p in range(1 << d, 2 << d) if all(mod(p, q) for q in range(2, 1 << d))] for d in (1, 2, 3)}
assert IRR == {1: [2, 3], 2: [7], 3: [11, 13]}
assert all(sum(d * len(IRR[d]) for d in IRR if n % d == 0) == 2 ** n for n in (1, 2, 3))


def tex(p):
    terms = [("1", "t")[i] if i < 2 else f"t^{i}" for i in range(p.bit_length() - 1, -1, -1) if p >> i & 1]
    return " + ".join(terms)


ALT = ("Six columns on a horizontal line. The places t, t + 1 and infinity have height 1 and one dot. The place t^2 + t "
       "+ 1 has height 2 and two dots. The places t^3 + t + 1 and t^3 + t^2 + 1 have height 3 and three dots.")


@figure("t5-labs-places", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.0, 10.2, -0.75, 3.6)
    for d in (1, 2, 3):
        c.segment((-0.1, d), (10.1, d), color="light", width=0.5)
        c.label((-0.2, d), str(d), pos="left", size="footnotesize", color="muted")
    c.segment((-0.1, 0), (10.1, 0), color="ink", width=0.9)
    places = [(tex(2), 1), (tex(3), 1), (tex(7), 2), (tex(11), 3), (tex(13), 3), (r"\infty", 1)]
    for x, (name, d) in zip((0.7, 2.2, 4.0, 6.1, 8.2, 9.7), places):
        c.segment((x, 0), (x, d), color="accent", width=1.1)
        for i in range(d):
            c.point((x + 0.3 * (i - (d - 1) / 2), d), color="accent", r=2.2)
        if d > 1:
            c.segment((x - 0.15 * (d - 1), d), (x + 0.15 * (d - 1), d), color="accent", width=1.1)
        c.label((x, 0), name, pos="below", size="footnotesize", gap=4)
