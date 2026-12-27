"""C9, Chapter 5, fig:rsac-sieve. Smooth values of x^2 - N near sqrt(N) for N = 1005799, and their exponents.

The program computes Q(x) = x^2 - N for x = 1003, ..., 1022, finds the values that are 11-smooth, and asserts that
they are at 1003, 1006 and 1007, with the exponents of the caption, and that each column of exponents is even in sum.
"""

from math import isqrt, log10

from mhb.figlib import figure, style, tint

N = 1005799
BASE = [2, 3, 5, 7, 11]
S = isqrt(N)
assert S == 1002
XS = list(range(S + 1, S + 21))


def exponents(v):
    out = []
    for p in BASE:
        e = 0
        while v % p == 0:
            v //= p
            e += 1
        out.append(e)
    return out, v == 1


SMOOTH = [x for x in XS if exponents(x * x - N)[1]]
assert SMOOTH == [1003, 1006, 1007]
ROWS = [exponents(x * x - N)[0] for x in SMOOTH]
assert [x * x - N for x in SMOOTH] == [210, 6237, 8250]
assert ROWS == [[1, 1, 1, 1, 0], [0, 4, 0, 1, 1], [1, 1, 3, 0, 1]]
assert all(sum(r[j] for r in ROWS) % 2 == 0 for j in range(5))

ALT = ("Two panels. Left: twenty dots for the values x squared minus 1005799 for x from 1003 to 1022, on a "
       "logarithmic scale from about 10 to the 2.3 to 10 to the 4.6. The dots at 1003, 1006 and 1007 are filled and "
       "the others are open. Right: a table with rows 1003, 1006 and 1007 and columns 2, 3, 5, 7 and 11 holding the "
       "exponents 1 1 1 1 0, 0 4 0 1 1 and 1 1 3 0 1. The odd entries are shaded, and each column has two of them.")


@figure("c9-rsac-sieve", size=(5.3, 2.3), panels=2, aspect="auto", alt=ALT)
def sieve(a, b):
    a.axes(1002, 1023, 2, 5, xlabel="x", ylabel="", xticks=(1003, 1008, 1013, 1018), yticks=(2, 3, 4, 5),
           yticklabels=("10^2", "10^3", "10^4", "10^5"), origin=(1002, 2), zero="", over=0.3)
    for x in XS:
        y = log10(x * x - N)
        a.point((x, y), color="accent" if x in SMOOTH else "ink", hollow=x not in SMOOTH, r=1.8)
    a.label((1003, log10(210)), "210", pos="right", size="scriptsize", gap=4)
    a.caption = "the values $Q(x)$"
    b.view(-1.6, 5.2, -0.4, 3.6)
    for j, p in enumerate(BASE):
        b.label((j + 0.5, 3.2), str(p), pos="center", size="footnotesize")
    for i, (x, row) in enumerate(zip(SMOOTH, ROWS)):
        yy = 2.5 - i
        b.label((-0.15, yy), str(x), pos="left", size="footnotesize", gap=2)
        for j, e in enumerate(row):
            fill = tint("accent", 0.7) if e % 2 else None
            b.polygon([(j, yy - 0.5), (j + 1, yy - 0.5), (j + 1, yy + 0.5), (j, yy + 0.5)], fill=fill, color="muted",
                      width=style.GRID)
            b.label((j + 0.5, yy), str(e), pos="center", size="footnotesize")
    b.caption = "exponents over the factor base"
