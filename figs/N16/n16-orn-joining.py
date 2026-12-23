"""N16, Chapter 9, fig:orn-joining. Three joinings of the shift of (1/2, 1/2) with itself on the unit square.

A pair (x, y) of texts is the point with the binary digits x_0 x_1 ... and y_0 y_1 .... In the joining with the parameter
s the places are independent and x_i = y_i with probability s. The program draws the masses of the 2^n x 2^n squares: uniform for
s = 1/2, the diagonal for s = 1, and n = 5 for s = 0.9. It asserts that all rows and columns have the mass 2^-n.
"""

from mhb.figlib import FULL, figure, tint

n = 5
M = 2 ** n


def mass(i, j, s):
    d = bin(i ^ j).count("1")
    return (s / 2) ** (n - d) * ((1 - s) / 2) ** d


for s in (0.5, 0.9, 1.0):
    for i in range(M):
        assert abs(sum(mass(i, j, s) for j in range(M)) - 1 / M) < 1e-12
        assert abs(sum(mass(j, i, s) for j in range(M)) - 1 / M) < 1e-12
assert all(abs(mass(i, j, 0.5) - 1 / M ** 2) < 1e-15 for i in range(M) for j in range(M))

ALT = ("Three squares. In the first the shade is the same everywhere. In the second the shade is dark near the diagonal and "
       "lighter in blocks away from it, in a pattern that repeats at each scale. The third has only the diagonal.")


@figure("n16-orn-joining", size=(FULL * 0.95, 1.9), panels=3, share=False, alt=ALT)
def joining(a, b, c):
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("accent", 0.8), color=None)
    top = mass(0, 0, 0.9)
    for i in range(M):
        for j in range(M):
            t = (mass(i, j, 0.9) / top) ** 0.35
            if t < 0.08:
                continue
            x, y = i / M, j / M
            b.polygon([(x, y), (x + 1 / M, y), (x + 1 / M, y + 1 / M), (x, y + 1 / M)],
                      fill=tint("accent", round(1 - t, 2)), color=None)
    c.segment((0, 0), (1, 1), color="accent", width=1.6)
    for k in (a, b, c):
        k.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
        k.label((0.5, 0), "x", pos="below", gap=3)
        k.label((0, 0.5), "y", pos="left", gap=3)
