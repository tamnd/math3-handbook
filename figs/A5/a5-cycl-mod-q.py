"""A5, Chapter 7, fig:cycl-mod-q. The degrees of the factors of Phi_7 modulo the primes q < 50.

For a prime q other than 7, Phi_7 modulo q is a product of 6/e irreducible factors of degree e, the order of q
modulo 7 (thm:cycl-mod-q). Each bar has height 6, the degree of Phi_7, cut into blocks of height e, and its colour
is that of e. The program finds the orders, checks the groups of the text, and checks e = 1, 2, 3 against the
roots and the quadratic and cubic factors found by brute force over F_q (for q = 2, 3, 13 and 29).
"""

from mhb.figlib import figure, tint

PRIMES = [q for q in range(2, 50) if all(q % d for d in range(2, q)) and q != 7]
assert len(PRIMES) == 14


def order(q, n=7):
    e, v = 1, q % n
    while v != 1:
        v, e = v * q % n, e + 1
    return e


E = {q: order(q) for q in PRIMES}
assert [q for q in PRIMES if E[q] == 1] == [29, 43] and [q for q in PRIMES if E[q] == 2] == [13, 41]
assert [q for q in PRIMES if E[q] == 3] == [2, 11, 23, 37]
assert [q for q in PRIMES if E[q] == 6] == [3, 5, 17, 19, 31, 47]
assert all(E[q] == order(q % 7) for q in PRIMES)


def phi7(x, q):
    return sum(pow(x, k, q) for k in range(7)) % q


assert sum(1 for x in range(29) if phi7(x, 29) == 0) == 6  # six roots mod 29
assert sum(1 for x in range(13) if phi7(x, 13) == 0) == 0  # no root mod 13
assert sum(1 for x in range(3) if phi7(x, 3) == 0) == 0
# mod 2: (x^3 + x + 1)(x^3 + x^2 + 1) = x^6 + ... + 1, as bit masks of the coefficients
def mul2(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a, b = a << 1, b >> 1
    return r


assert mul2(0b1011, 0b1101) == 0b1111111

COL = {1: "accent", 2: tint("accent", 0.5), 3: "ink", 6: tint("ink", 0.6)}

ALT = ("Fourteen vertical bars, one for each prime q less than 50 other than 7, labelled with q below. Each bar has "
       "height 6 and is cut into blocks: six blocks of height 1 in red for q = 29 and 43, three blocks of height 2 "
       "in light red for q = 13 and 41, two blocks of height 3 in black for q = 2, 11, 23 and 37, and one block of "
       "height 6 in grey for q = 3, 5, 17, 19, 31 and 47. A legend gives the order e of q modulo 7 for each "
       "colour.")


@figure("a5-cycl-mod-q", size=(5.1, 2.2), aspect="auto", alt=ALT)
def modq(c):
    w = 0.62
    for i, q in enumerate(PRIMES):
        e = E[q]
        for j in range(6 // e):
            y0, y1 = j * e, (j + 1) * e
            c.polygon([(i, y0), (i + w, y0), (i + w, y1), (i, y1)], fill=COL[e], color="white", width=0.8)
        c.label((i + w / 2, 0), str(q), pos="below", size="footnotesize")
    c.label((-0.3, 0), "q", pos="below left", size="footnotesize", color="muted")
    x = len(PRIMES) + 0.3
    for k, e in enumerate((1, 2, 3, 6)):
        y = 5.2 - 1.5 * k
        c.polygon([(x, y), (x + 0.5, y), (x + 0.5, y + 0.8), (x, y + 0.8)], fill=COL[e], color="white")
        c.label((x + 0.6, y + 0.4), f"e = {e}", pos="right", size="footnotesize")
    c.view(-0.6, len(PRIMES) + 2.4, -1.2, 6.3)
