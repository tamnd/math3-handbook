"""A4, Chapter 6, fig:irrt-f2-tree. The monic polynomials of degree 1 to 4 over F_2, as a tree.

A polynomial is written by its coefficients from the top down, so 10011 is x^4 + x + 1. The children of f are xf and
xf + 1, so each monic polynomial of degree n + 1 has exactly one parent. The program tests each of the 30 polynomials
for irreducibility by trial division, and checks the counts N_2(n) = 2, 1, 2, 3 against Gauss's formula.
"""

from mhb.figlib import FULL, figure


def rem(f, g):
    """The remainder of f by g over F_2; polynomials are ints, bit i the coefficient of x^i."""
    dg = g.bit_length()
    while f.bit_length() >= dg:
        f ^= g << (f.bit_length() - dg)
    return f


def irreducible(f):
    n = f.bit_length() - 1
    return n >= 1 and all(rem(f, g) for d in range(1, n // 2 + 1) for g in range(1 << d, 1 << (d + 1)))


def gauss(n):
    s = 2 ** n
    for d in range(1, n):
        if n % d == 0:
            s -= d * gauss(d)
    return s // n


LEVELS = [list(range(1 << n, 1 << (n + 1))) for n in range(1, 5)]
IRR = {f for row in LEVELS for f in row if irreducible(f)}
assert [sum(f in IRR for f in row) for row in LEVELS] == [2, 1, 2, 3] == [gauss(n) for n in range(1, 5)]
assert 0b10011 in IRR and 0b10101 not in IRR and 0b111 in IRR

ALT = ("A tree drawn from left to right. The first column holds 10 and 11, the polynomials x and x + 1. Each node "
       "has two children to its right, f0 and f1, that is xf and xf + 1. The fourth column holds the sixteen "
       "polynomials 10000 to 11111. Filled circles mark the irreducible ones: 10 and 11; 111; 1011 and 1101; and "
       "10011, 11001 and 11111.")

DX, H = 1.5, 3.2


def y_of(n, k):
    """The height of node k in column n (columns 1 to 4), centred over its leaves."""
    leaves = 1 << (4 - n)
    return H - (k * leaves + (leaves - 1) / 2) * H / 15


@figure("a4-irrt-f2-tree", size=(FULL, 3.2), aspect="auto", alt=ALT)
def tree(c):
    for n, row in enumerate(LEVELS, start=1):
        x = (n - 1) * DX
        c.text((x + 0.3, H + 0.32), f"degree {n}", size="scriptsize")
        for k, f in enumerate(row):
            y = y_of(n, k)
            if n < 4:
                for j in (0, 1):
                    c.segment((x + 0.1 + 0.1 * n, y), (x + DX - 0.08, y_of(n + 1, 2 * k + j)), color="muted",
                              width=0.4)
            irr = f in IRR
            c.point((x, y), color="accent" if irr else "ink", hollow=not irr, r=2.3 if irr else 1.7)
            c.label((x, y), bin(f)[2:], pos="right", size="scriptsize", math=False, gap=3.2)
