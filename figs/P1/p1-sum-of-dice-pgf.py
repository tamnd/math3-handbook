"""P1, Chapter 9, fig:gf-sum-of-dice. Sums of dice by multiplying pgfs.

Panel (a): the 6 x 6 table of the products s^i s^j of (s + ... + s^6)^2, each cell with the exponent i + j; the six
cells with i + j = 7 are in the accent. Panel (b): the coefficients of G(s)^2, the law of the sum of two dice. Panel
(c): the coefficients of G(s)^3. The program multiplies the polynomials and checks 6/36 at 7 and 27/216 at 10 and 11.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

DIE = [Fraction(0)] + [Fraction(1, 6)] * 6


def mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


TWO = mul(DIE, DIE)
THREE = mul(TWO, DIE)
assert sum(TWO) == 1 and sum(THREE) == 1
assert TWO[7] == Fraction(6, 36) and max(TWO) == TWO[7]
assert THREE[10] == THREE[11] == Fraction(27, 216) and max(THREE) == THREE[10]

ALT = ("Three panels. (a) A six by six grid of cells, each with a number from 2 to 12; the six cells with 7 run along "
       "one diagonal and are shaded. (b) Bars over 2 to 12 that rise to a peak at 7 and fall again, a triangle. "
       "(c) Bars over 3 to 18 in a rounded hill with two equal highest bars at 10 and 11.")

SC = 30  # bar heights are probabilities times SC, to give the panels the shape of the grid


@figure("p1-sum-of-dice-pgf", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def dice(a, b, c):
    for i in range(1, 7):
        for j in range(1, 7):
            x0, y0 = j - 1, 6 - i
            fill = tint("accent", 0.7) if i + j == 7 else None
            a.polygon([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], fill=fill, color="light",
                      width=style.GRID)
            a.label((x0 + 0.5, y0 + 0.5), str(i + j), pos="center", size="scriptsize")
        a.label((-0.05, 6 - i + 0.5), rf"s^{i}", pos="left", size="scriptsize", color="muted")
        a.label((i - 0.5, 6.05), rf"s^{i}", pos="above", size="scriptsize", color="muted")
    a.caption = "exponents of $s^i s^j$"
    for k in range(2, 13):
        h = float(TWO[k]) * SC
        b.polygon([(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, h), (k - 0.4, h)],
                  fill=tint("accent", 0.3 if k == 7 else 0.7), color="ink", width=style.GRID)
    b.axes(1.3, 12.7, 0, 6, xlabel="", ylabel="", xticks=[2, 7, 12], yticks=[SC / 36, SC * 6 / 36],
           yticklabels=[r"$\frac{1}{36}$", r"$\frac{6}{36}$"], origin=(1.3, 0), zero="")
    b.caption = "two dice"
    for k in range(3, 19):
        h = float(THREE[k]) * SC * 1.4
        c.polygon([(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, h), (k - 0.4, h)],
                  fill=tint("accent", 0.3 if k in (10, 11) else 0.7), color="ink", width=style.GRID)
    c.axes(2.3, 18.7, 0, 6, xlabel="", ylabel="", xticks=[3, 10, 18], yticks=[SC * 1.4 * 27 / 216],
           yticklabels=[r"$\frac{27}{216}$"], origin=(2.3, 0), zero="")
    c.caption = "three dice"
