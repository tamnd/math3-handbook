"""A4, Chapter 1, fig:rng-opening. The multiplication table of Z/12, with the units, the zero divisors and 0 marked.

The headings of the rows and columns are 0, 1, ..., 11. A heading is shaded by the class of its element: a unit (the
four numbers prime to 12), a zero divisor (the seven other nonzero numbers) or 0. A cell with the product 0 is shaded
dark, and a cell with the product 1 is ringed. The program checks that each nonzero element is a unit or a zero
divisor and not both, that the units are the rows with a ringed cell, and that the zero divisors are the nonzero rows
with a dark cell off the column 0.
"""

from math import gcd

from mhb.figlib import figure, style, tint

N = 12
E = list(range(N))
T = [[a * b % N for b in E] for a in E]
UNITS = [a for a in E if any(T[a][b] == 1 for b in E)]
ZD = [a for a in E if a and any(T[a][b] == 0 for b in E if b)]
assert UNITS == [a for a in E if gcd(a, N) == 1] == [1, 5, 7, 11]
assert ZD == [2, 3, 4, 6, 8, 9, 10] and not set(UNITS) & set(ZD)
assert sorted(UNITS + ZD + [0]) == E


def shade(a):
    if a == 0:
        return tint("ink", 0.75)
    return tint("series1", 0.6) if a in UNITS else tint("series2", 0.6)


ALT = ("A twelve by twelve multiplication table modulo 12, with headings 0 to 11. The headings 1, 5, 7 and 11 are "
       "shaded as units, the headings 2, 3, 4, 6, 8, 9 and 10 as zero divisors, and 0 in grey. Cells that hold 0 are "
       "shaded dark, and each cell that holds 1 is ringed; the ringed cells lie only in the rows of the units.")


@figure("a4-rng-opening", size=(3.9, 3.6), alt=ALT)
def opening(c):
    for i, a in enumerate(E):
        y = N - 1 - i
        for p in [(-1, y), (i, N)]:
            x0, y0 = p
            c.path([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], closed=True, color="white", width=0.6,
                   fill=shade(a))
        c.label((-0.5, y + 0.5), str(a), pos="center", size="scriptsize")
        c.label((i + 0.5, N + 0.5), str(a), pos="center", size="scriptsize")
        for j in E:
            v = T[a][j]
            fill = tint("ink", 0.55) if v == 0 else tint("ink", 0.96)
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="white", width=0.6,
                   fill=fill)
            c.label((j + 0.5, y + 0.5), str(v), pos="center", size="scriptsize",
                    color="white" if v == 0 else "ink")
            if v == 1:
                c.circle((j + 0.5, y + 0.5), 0.42, color="ink", width=style.VECTOR)
    c.label((-0.5, N + 0.5), r"\cdot", pos="center", size="scriptsize")
