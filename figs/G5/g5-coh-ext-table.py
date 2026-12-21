"""G5, Chapter 9, fig:coh-ext-table. The orders of Ext(Z/m, Z/n) and Tor(Z/m, Z/n) for 1 <= m, n <= 6.

The rows are m = 1, ..., 6 (m = 1 at the top) and the columns n = 1, ..., 6. The program computes both groups from the
free resolution 0 -> Z -(m)-> Z -> Z/m -> 0 by counting elements of Z/n: Ext(Z/m, Z/n) is the cokernel of the
multiplication by m on Z/n, and Tor(Z/m, Z/n) is its kernel. It checks that both orders are gcd(m, n). A cell is
shaded darker when the order is larger: the tint goes from 0.92 for the order 1 to 0.45 for the order 6.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 6


def ext_order(m, n):
    image = {(m * x) % n for x in range(n)}
    return n // len(image)


def tor_order(m, n):
    return sum(1 for x in range(n) if (m * x) % n == 0)


for m in range(1, N + 1):
    for n in range(1, N + 1):
        assert ext_order(m, n) == tor_order(m, n) == math.gcd(m, n), (m, n)
assert ext_order(4, 6) == 2 and ext_order(6, 6) == 6

ALT = ("Two six by six tables with the rows m and the columns n from 1 to 6. Each cell holds the order of the "
       "group, which is the greatest common divisor of m and n, and a larger order is a darker cell. The two tables "
       "are the same: the diagonal holds 1 to 6, the cells with m and n even hold at least 2, and most other cells "
       "hold 1.")


def table(c, order, head):
    for m in range(1, N + 1):
        y = N - m
        c.label((-0.45, y + 0.5), str(m), pos="center", size="footnotesize")
        for n in range(1, N + 1):
            g = order(m, n)
            k = 0.92 - 0.47 * (g - 1) / (N - 1)
            c.polygon([(n - 1, y), (n, y), (n, y + 1), (n - 1, y + 1)], fill=tint("accent", k), color="muted",
                      width=0.4)
            c.label((n - 0.5, y + 0.5), str(g), pos="center", size="footnotesize")
    for n in range(1, N + 1):
        c.label((n - 0.5, N + 0.1), str(n), pos="above", size="footnotesize", gap=1)
    c.label((-0.45, N + 0.1), "m \\backslash n", pos="above", size="scriptsize", gap=1)
    c.label((N / 2, N + 0.75), head, pos="above", size="footnotesize", gap=1)
    c.view(-0.9, N + 0.1, -0.1, N + 1.45)


@figure("g5-coh-ext-table", size=(FULL * 0.85, 2.3), panels=2, alt=ALT)
def plot(a, b):
    table(a, ext_order, "|\\operatorname{Ext}(\\mathbb{Z}/m, \\mathbb{Z}/n)|")
    table(b, tor_order, "|\\operatorname{Tor}(\\mathbb{Z}/m, \\mathbb{Z}/n)|")
