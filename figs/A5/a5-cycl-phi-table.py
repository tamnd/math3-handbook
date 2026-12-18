"""A5, Chapter 7, fig:cycl-phi-table. The coefficients of Phi_n for n <= 30, and the start of Phi_105.

Row n holds the coefficients of Phi_n from the constant term on the left, one cell each: dark for 1, light for -1,
empty for 0. Below the grid, the coefficients of Phi_105 at x^0, ..., x^12, with the -2 at x^7 in the accent.
The program computes Phi_n by exact division of x^n - 1 by the Phi_d with d a proper divisor of n. It checks that
every coefficient for n <= 30 is 0, 1 or -1, that the degree is phi(n), and the start of Phi_105.
"""

from math import gcd

from mhb.figlib import figure, tint


def div(f, g):  # exact division by a monic g, coefficients from the constant term
    f = f[:]
    q = [0] * (len(f) - len(g) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = f[i + len(g) - 1]
        for j, b in enumerate(g):
            f[i + j] -= q[i] * b
    assert not any(f)
    return q


PHI = {}


def phi(n):
    if n not in PHI:
        f = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                f = div(f, phi(d))
        PHI[n] = f
    return PHI[n]


N = 30
for n in range(1, N + 1):
    assert set(phi(n)) <= {0, 1, -1}
    assert len(phi(n)) - 1 == sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)
P105 = phi(105)[:13]
assert P105 == [1, 1, 1, 0, 0, -1, -1, -2, -1, -1, 0, 0, 1]
assert len(phi(105)) - 1 == 48 and phi(105)[41] == -2 and min(phi(105)) == -2

ALT = ("A grid of small cells with 30 rows, row n for the n-th cyclotomic polynomial, its coefficients from the "
       "constant term on the left. Dark cells are 1, light cells are minus 1, empty cells 0. Row 29 is the longest, "
       "with 29 dark cells. Below the grid a separate row shows the first 13 coefficients of Phi 105: 1, 1, 1, 0, 0, "
       "minus 1, minus 1, minus 2, minus 1, minus 1, 0, 0, 1, with the cell of minus 2 at x to the seventh in red.")

DARK, LIGHT = tint("ink", 0.2), tint("ink", 0.72)


def cell(c, x, y, v):
    if v:
        c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=DARK if v == 1 else LIGHT, color="white",
                  width=0.3)


@figure("a5-cycl-phi-table", size=(5.1, 3.5), alt=ALT)
def table(c):
    top = 0.0
    for n in range(1, N + 1):
        y = top - n
        for k, v in enumerate(phi(n)):
            cell(c, k, y, v)
        if n == 1 or n % 5 == 0:
            c.label((-0.3, y + 0.5), str(n), pos="left", size="scriptsize", color="muted")
    for k in (0, 10, 20):
        c.label((k + 0.5, top + 0.1), f"x^{{{k}}}", pos="above", size="scriptsize", color="muted")
    c.label((-2.6, -15.5), "n", pos="center", size="scriptsize", color="muted")
    y = top - N - 3
    for k, v in enumerate(P105):
        if v == -2:
            c.polygon([(k, y), (k + 1, y), (k + 1, y + 1), (k, y + 1)], fill="accent", color="white", width=0.3)
            c.label((k + 0.5, y), "-2", pos="below", size="scriptsize", color="accent")
        else:
            cell(c, k, y, v)
    c.polygon([(0, y), (13, y), (13, y + 1), (0, y + 1)], color="muted", width=0.3)
    c.label((-0.3, y + 0.5), r"\Phi_{105}", pos="left", size="scriptsize")
    c.label((13.3, y + 0.5), r"\cdots", pos="right", size="scriptsize", color="muted")
    c.view(-3.5, 29.5, y - 2.0, top + 1.6)
