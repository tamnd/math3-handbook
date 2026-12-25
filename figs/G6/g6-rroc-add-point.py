"""G6, Chapter 6, fig:rroc-add-point. l and h^1 of n infinity on y^2 = x^5 - 1, for n = -2 to 5.

The bar above the axis has the height l(n infinity), the number of the monomials x^i y^j with j <= 1 and
2i + 5j <= n. The bar below the axis has the height h^1 = l - (n - 1), from the first form of the theorem with g = 2.
The program checks that at each step exactly one of the two changes, and by one.
"""

from mhb.figlib import FULL, figure

NS = range(-2, 6)


def ell(n):
    return sum(1 for i in range(max(n, -1) + 1) for j in (0, 1) if 2 * i + 5 * j <= n)


L = [ell(n) for n in NS]
H = [ell(n) - (n - 1) for n in NS]
assert L == [0, 0, 1, 1, 2, 2, 3, 4] and H == [3, 2, 2, 1, 1, 0, 0, 0]
assert H == [ell(2 - n) for n in NS]
for k in range(len(L) - 1):
    assert (L[k + 1] - L[k], H[k] - H[k + 1]) in ((1, 0), (0, 1))

ALT = ("A bar chart over the numbers minus 2 to 5. The bars above the axis have the heights 0, 0, 1, 1, 2, 2, 3, 4. The "
       "bars below it have the lengths 3, 2, 2, 1, 1, 0, 0, 0. A bar is a stack of unit squares.")


@figure("g6-rroc-add-point", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def plot(c):
    w, gap = 0.3, 0.42
    for n, a, b in zip(NS, L, H):
        for k in range(a):
            c.region([(n - w, gap + k), (n + w, gap + k), (n + w, gap + k + 1), (n - w, gap + k + 1)], color="series1",
                     k=0.7, edge="series1", width=0.7)
        for k in range(b):
            c.region([(n - w, -gap - k), (n + w, -gap - k), (n + w, -gap - k - 1), (n - w, -gap - k - 1)],
                     color="series2", k=0.7, edge="series2", width=0.7)
        c.label((n, 0), str(n), pos="center", size="footnotesize")
    c.label((-2.7, 0), "n", pos="left", size="footnotesize")
    c.label((-2.7, 2.2), r"l(n \infty)", pos="left", size="footnotesize", color="series1")
    c.label((-2.7, -2.2), r"h^1(n \infty)", pos="left", size="footnotesize", color="series2")
