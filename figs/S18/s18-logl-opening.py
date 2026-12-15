"""S18, Chapter 8, fig:logl-opening (index.md).

A table of n and 2^n for n = 0..21 in two blocks of 11 columns. The cells n = 9, 12 and 21 are shaded:
2^9 = 512, 2^12 = 4096 and 2^21 = 2 097 152 = 512 * 4096.
"""
from mhb.figlib import FULL, figure

N = list(range(22))
assert 2 ** 9 == 512 and 2 ** 12 == 4096 and 2 ** 21 == 512 * 4096 == 2097152
MARK = {9, 12, 21}


def cell(n):
    """The column and the top row of the exponent n."""
    return (n % 11, 3 if n < 11 else 1)


def grouped(v):
    s = str(v)
    out = ""
    while len(s) > 3:
        out = r"\," + s[-3:] + out
        s = s[:-3]
    return s + out


@figure("s18-logl-opening", size=(FULL, 1.45), aspect="auto", alt="A table with two blocks. Each block has a row of exponents n and below it a row of the powers 2 to the n, for n from 0 to 21. The cells for n = 9 (512), n = 12 (4096) and n = 21 (2097152) are shaded.")
def fig(c):
    for top in (3, 1):
        for y in (top + 0.5, top - 0.5, top - 1.5):
            c.segment((-1.2, y), (10.5, y), color="muted", width=0.4)
        c.text((-0.75, top), "$n$", size="scriptsize")
        c.text((-0.75, top - 1), "$2^n$", size="scriptsize")
    for n in N:
        x, y = cell(n)
        if n in MARK:
            c.region([(x - 0.5, y + 0.5), (x + 0.5, y + 0.5), (x + 0.5, y - 1.5), (x - 0.5, y - 1.5)], color="accent")
        c.label((x, y), str(n), pos="center", size="scriptsize", color="accent" if n in MARK else "ink")
        c.label((x, y - 1), grouped(2 ** n), pos="center", size="scriptsize")
