"""D15, Chapter 6, fig:skch-signs. The counts f = (9, 4, 3, 2, 2) of the stream of Section 6.1 with two sign
vectors of the AMS sketch. A bar of height s_i f_i points up for the sign +1 and down for -1.

The program builds the field with 8 elements modulo x^3 + x + 1 and the signs s_i = (-1)^(last bit of
c_0 + c_1 i + c_2 i^2 + c_3 i^3). It checks that the seeds (3, 5, 0, 0) and (1, 2, 3, 4) give the signs
(+, +, -, -, +) and (+, -, -, -, -) of ex:skch-ams-signs and ex:skch-ams-field, with Z = 10 and Z = -2, and
that Z^2 has the mean 114 = F_2 and the variance 12132 over all 4096 seeds.
"""

from itertools import product

from mhb.figlib import figure, style

F = [9, 4, 3, 2, 2]


def mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 0b1011
    return r


def sign(c, x):
    v = 0
    for coef in reversed(c):
        v = mul(v, x) ^ coef
    return -1 if v & 1 else 1


def signs(c):
    return [sign(c, i + 1) for i in range(5)]


def zval(s):
    return sum(si * fi for si, fi in zip(s, F))


S1, S2 = signs((3, 5, 0, 0)), signs((1, 2, 3, 4))
assert S1 == [1, 1, -1, -1, 1] and S2 == [1, -1, -1, -1, -1]
assert zval(S1) == 10 and zval(S2) == -2
ZS = [zval(signs(c)) for c in product(range(8), repeat=4)]
assert len(ZS) == 4096 and sum(z * z for z in ZS) == 114 * 4096
assert sum(z ** 4 for z in ZS) * 4096 - sum(z * z for z in ZS) ** 2 == 12132 * 4096 ** 2

ALT = ("Two bar charts side by side, each with five bars for the letters a to e over a horizontal base line. Left, "
       "with the signs plus, plus, minus, minus, plus: bars of 9 and 4 up, 3 and 2 down, and 2 up; the title says "
       "Z = 10. Right, with the signs plus, minus, minus, minus, minus: a bar of 9 up and bars of 4, 3, 2 and 2 "
       "down; the title says Z = -2.")

LET = "abcde"


@figure("d15-skch-signs", size=(4.5, 2.1), aspect="auto", alt=ALT)
def draw(c):
    for off, s, z in [(0.0, S1, 10), (7.0, S2, -2)]:
        c.segment((off, 0), (off + 5.6, 0), color="ink", width=style.AXIS)
        for i in range(5):
            h = s[i] * F[i]
            x = off + 0.4 + 1.05 * i
            bar = [(x, 0), (x + 0.7, 0), (x + 0.7, h), (x, h)]
            col = "series1" if h > 0 else "series2"
            c.region(bar, color=col, k=0.55)
            c.polygon(bar, color="ink", width=style.CTRL)
            c.label((x + 0.35, h), ("+" if h > 0 else "-") + str(F[i]), pos="above" if h > 0 else "below",
                    size="scriptsize", gap=1.2)
            c.label((x + 0.35, 0), r"\mathtt{" + LET[i] + "}", pos="below" if h > 0 else "above",
                    size="scriptsize", gap=1.5)
        c.label((off + 2.8, 11.2), f"Z = {z}", pos="center", size="footnotesize")
