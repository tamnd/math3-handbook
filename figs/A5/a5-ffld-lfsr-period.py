"""A5, Chapter 5, fig:ffld-lfsr-period. The periods of the shift registers of length 4 over F_2.

A register with feedback polynomial f = x^4 + a x^3 + b x^2 + c x + 1 is multiplication by x in F_2[x]/(f). Started
from 1000 it returns after e steps, where e is the order of x modulo f. For the eight choices of a, b, c the periods
are 15 for x^4 + x + 1 and x^4 + x^3 + 1 (irreducible, x a generator of F_16^x), 5 for x^4 + x^3 + x^2 + x + 1
(irreducible, but x has order 5), 7 for (x + 1)(x^3 + x + 1) and (x + 1)(x^3 + x^2 + 1), 6 for (x^2 + x + 1)^2 and
for (x + 1)^2 (x^2 + x + 1), and 4 for x^4 + 1 = (x + 1)^4. Only the first two reach the largest period 15. The
program computes each order and each factorization.
"""

from mhb.figlib import figure, tint


def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def pmod(a, m):
    dm = m.bit_length()
    while a.bit_length() >= dm:
        a ^= m << (a.bit_length() - dm)
    return a


def order(f):
    e, y = 1, 0b10
    while y != 1:
        y = pmod(pmul(y, 0b10), f)
        e += 1
    return e


def irreducible(f):
    d = f.bit_length() - 1
    return d >= 1 and all(pmod(f, g) != 0 for g in range(2, 1 << d) if 0 < g.bit_length() - 1 <= d // 2)


def factor(f):
    out, g = [], 2
    while f.bit_length() > 1:
        if irreducible(g) and pmod(f, g) == 0:
            out.append(g)
            q, r = 0, f  # f // g
            while r.bit_length() >= g.bit_length():
                s = r.bit_length() - g.bit_length()
                q ^= 1 << s
                r ^= g << s
            f = q
        else:
            g += 1
    return out


def ptex(f):
    terms = []
    for k in range(f.bit_length() - 1, -1, -1):
        if f >> k & 1:
            terms.append("1" if k == 0 else ("x" if k == 1 else f"x^{k}"))
    return " + ".join(terms)


def ftex(fs):
    out = []
    for g in sorted(set(fs), key=lambda g: (g.bit_length(), g)):
        m = fs.count(g)
        base = ptex(g)
        if len(set(fs)) == 1 and m == 1:
            return r"\text{irreducible}"
        base = base if g.bit_length() == 2 and m == 1 and base == "x" else f"({base})"
        out.append(base + (f"^{m}" if m > 1 else ""))
    return " ".join(out)


POLYS = [0b10001 | a << 3 | b << 2 | c << 1 for a in (0, 1) for b in (0, 1) for c in (0, 1)]
ROWS = sorted(((order(f), f, factor(f)) for f in POLYS), key=lambda r: (-r[0], r[1]))
PER = {ptex(f): e for e, f, _ in ROWS}
assert PER == {"x^4 + x + 1": 15, "x^4 + x^3 + 1": 15, "x^4 + x^3 + x^2 + x + 1": 5, "x^4 + x^2 + 1": 6,
               "x^4 + 1": 4, "x^4 + x^3 + x + 1": 6, "x^4 + x^2 + x + 1": 7, "x^4 + x^3 + x^2 + 1": 7}
assert factor(0b10001) == [0b11] * 4 and factor(0b10101) == [0b111, 0b111]
assert sorted(factor(0b11011)) == [0b11, 0b11, 0b111]
assert sorted(factor(0b10111)) == [0b11, 0b1101] and sorted(factor(0b11101)) == [0b11, 0b1011]
for e, f, _ in ROWS:
    assert pmod((1 << e) ^ 1, f) == 0  # f divides x^e - 1

ALT = ("Horizontal bars for the eight feedback polynomials x to the 4 plus a x cubed plus b x squared plus c x plus 1 "
       "over F 2, each with its factorization, and the length of each bar the period of the register. x to the 4 plus "
       "x plus 1 and x to the 4 plus x cubed plus 1 reach 15. Then x to the 4 plus x squared plus x plus 1 and x to the "
       "4 plus x cubed plus x squared plus 1, with period 7; x to the 4 plus x squared plus 1 and x to the 4 plus x "
       "cubed plus x plus 1, period 6; x to the 4 plus x cubed plus x squared plus x plus 1, period 5; and x to the 4 "
       "plus 1, period 4.")


@figure("a5-ffld-lfsr-period", size=(5.3, 2.7), aspect="auto", alt=ALT)
def periods(c):
    X0 = 0.0
    sc = 0.17
    for i, (e, f, fs) in enumerate(ROWS):
        y = -i
        full = e == 15
        c.polygon([(X0, y - 0.32), (X0 + sc * e, y - 0.32), (X0 + sc * e, y + 0.32), (X0, y + 0.32)],
                  fill=tint("accent", 0.35 if full else 0.75), color="accent", width=0.6)
        c.label((X0 + sc * e, y), str(e), pos="right", size="footnotesize")
        c.label((-5.6, y), ptex(f), pos="right", size="footnotesize")
        c.label((-2.85, y), ftex(fs), pos="right", size="footnotesize", color="muted")
    c.segment((X0, 0.5), (X0, -7.5), color="ink", width=0.5)
    c.label((-5.6, 0.85), r"\text{feedback } f", pos="right", size="footnotesize")
    c.label((-2.85, 0.85), r"\text{factors}", pos="right", size="footnotesize")
    c.label((X0, 0.85), r"\text{period}", pos="right", size="footnotesize")
    c.view(-5.7, 3.1, -7.6, 1.2)
