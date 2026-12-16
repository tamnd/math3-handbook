"""F2, Chapter 11, fig:inc-coding. The Gödel number of the formula not (S(x) = 0), symbol by symbol: the symbol, its
number a_i, the prime power p_i^(a_i + 1), and the product.

The program checks the table of numbers, the primes, and that the product has 45 digits.
"""

from mhb.figlib import FULL, figure, tint

STRING = [(r"\neg", 2), (r"=", 9), (r"S", 13), (r"v_0", 17), (r"0", 12)]
PRIMES = [2, 3, 5, 7, 11]
VALUE = 1
for p, (_, a) in zip(PRIMES, STRING):
    VALUE *= p ** (a + 1)
assert VALUE == 2**3 * 3**10 * 5**14 * 7**18 * 11**13
assert len(str(VALUE)) == 45

ALT = ("Five columns, one for each symbol of the official string not, =, S, v0, 0. Each column shows the symbol, "
       "an arrow down to its number 2, 9, 13, 17, 12, and an arrow down to the prime power 2 to the 3, 3 to the "
       "10, 5 to the 14, 7 to the 18, 11 to the 13. A bracket under the powers leads to their product, the Gödel "
       "number, a number with 45 digits.")

H_IN = 1.55
X0, DX = 3.4, 2.2
YS, YN, YP = 3.35, 2.25, 1.15


@figure("f2-inc-coding", size=(FULL, H_IN), alt=ALT)
def coding(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    for y, words in ((YS, "symbol"), (YN, "number"), (YP, "prime power")):
        c.text((0.1, y), words, pos="right", size="footnotesize", color="muted")
    for i, ((s, a), p) in enumerate(zip(STRING, PRIMES)):
        x = X0 + DX * i
        c.rounded_rect(x - 0.4, YS - 0.3, x + 0.4, YS + 0.3, 0.12, color="muted", width=0.5)
        c.label((x, YS), s, pos="center", size="footnotesize")
        c.label((x, YN), rf"{a}", pos="center", size="footnotesize")
        c.label((x, YP), rf"{p}^{{{a + 1}}}", pos="center", size="footnotesize", color="accent")
        c.arrow((x, YS - 0.35), (x, YN + 0.25), color="muted", width=0.5)
        c.arrow((x, YN - 0.25), (x, YP + 0.3), color="muted", width=0.5)
    xl, xr = X0 - 0.4, X0 + DX * 4 + 0.4
    c.brace((xr, YP - 0.35), (xl, YP - 0.35), size="footnotesize")
    mid = 0.5 * (xl + xr)
    c.rounded_rect(mid - 3.6, 0.0, mid + 3.6, 0.5, 0.12, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.text((mid, 0.25), "product: the Gödel number, 45 digits", size="footnotesize")
