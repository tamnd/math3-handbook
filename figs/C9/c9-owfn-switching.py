"""C9, Chapter 2, fig:owfn-switching. The advantage of the search for a collision, for 64 and 128 bits.

For N = 2^64 and N = 2^128 the program computes the probability 1 - prod(1 - i/N) of a collision among q random
values, by the logarithm of the product, and the bound q(q-1)/(2N). It asserts the exponents -65 and -33 of the bound
for N = 2^128 with q = 2^32 and q = 2^48, the exponent -1 for N = 2^64 with q = 2^32, and that the bound holds.
"""

from math import expm1, log2

from mhb.figlib import figure, style


def bound(e, b):
    q = 2.0 ** e
    return q * (q - 1) / 2.0 ** (b + 1)


def collision(e, b):
    """1 - prod_{i<q}(1 - i/N), with log(1 - i/N) = -i/N - i^2/(2N^2) and the next terms dropped."""
    q, n = 2.0 ** e, 2.0 ** b
    return -expm1(-q * (q - 1) / (2 * n) - (q - 1) * q * (2 * q - 1) / (12 * n * n))


assert abs(log2(bound(32, 128)) + 65) < 1e-6 and abs(log2(bound(48, 128)) + 33) < 1e-6
assert abs(log2(bound(32, 64)) + 1) < 1e-6
for b in (64, 128):
    assert all(collision(e / 4, b) <= bound(e / 4, b) * (1 + 1e-9) for e in range(4, 2 * b + 1))

ALT = ("Two curves over the base 2 logarithm of the number q of queries, from 0 to 72, with the base 2 logarithm of the "
       "advantage from minus 80 to 0. Both rise with slope 2 and bend flat at 0. The solid curve for 64 bits reaches "
       "0 near q equal to 2 to the 32. The dashed curve for 128 bits is at minus 65 there, at minus 33 for 2 to the 48, "
       "and reaches 0 near 2 to the 64.")


@figure("c9-owfn-switching", size=(4.4, 2.4), aspect="auto", alt=ALT)
def advantage(c):
    c.axes(0, 76, -80, 6, xlabel=r"\log_2 q", ylabel=r"\log_2 \mathrm{Adv}", xticks=(16, 32, 48, 64),
           yticks=(-64, -32, 0), origin=(0, -80), zero="", over=0.0)
    for b, col, dash in ((64, "series1", "solid"), (128, "series2", "dashed")):
        pts = [(e / 4, log2(collision(e / 4, b))) for e in range(4, 289)]
        c.path([p for p in pts if p[1] >= -80], color=col, width=style.CURVE, dash=dash)
    c.point((32, -65), "-65", pos="below right", color="series2", size="footnotesize")
    c.point((48, -33), "-33", pos="below right", color="series2", size="footnotesize")
    c.text((12, -41), "64 bits", pos="left", size="footnotesize", color="series1", gap=5)
    c.text((40, -49), "128 bits", pos="left", size="footnotesize", color="series2", gap=5)
