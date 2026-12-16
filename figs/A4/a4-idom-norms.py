"""A4, Chapter 3, fig:idom-norms. The norms N(a + bi) = a² + b² of the Gaussian integers with |a|, |b| <= 4.

The cell of a + bi is in column a and row b, and it holds the norm, shaded from light (small) to dark (large). The
cells of z = 1 + i, w = 2 + i and zw = 1 + 3i are ringed, with N(z)N(w) = 2 · 5 = 10 = N(zw). The program checks the
product, and that no cell holds 3, 7, 11, 12, 14 or 15: these numbers are not sums of two squares.
"""

from mhb.figlib import FULL, figure, style, tint

R = 4
N = {(a, b): a * a + b * b for a in range(-R, R + 1) for b in range(-R, R + 1)}
z, w = complex(1, 1), complex(2, 1)
zw = z * w
assert zw == complex(1, 3)
MARK = [(1, 1), (2, 1), (1, 3)]
assert N[(1, 1)] * N[(2, 1)] == N[(1, 3)] == 10
assert not {3, 7, 11, 12, 14, 15} & set(N.values())
TOP = max(N.values())

ALT = ("A nine by nine grid of cells for a + bi with a and b from -4 to 4, with 0 in the middle cell. Each cell holds "
       "a² + b², shaded darker for larger values, so that the shades form rings about the center. The cells of "
       "1 + i (norm 2), 2 + i (norm 5) and 1 + 3i (norm 10) are ringed. The numbers 3, 7, 11 and 12 occur in no cell.")


@figure("a4-idom-norms", size=(3.2, 3.2), alt=ALT)
def norms(c):
    for (a, b), n in N.items():
        k = 0.92 - 0.72 * n / TOP
        c.path([(a, b), (a + 1, b), (a + 1, b + 1), (a, b + 1)], closed=True, color="white", width=0.6,
               fill=tint("series1", k))
        c.label((a + 0.5, b + 0.5), str(n), pos="center", size="scriptsize",
                color="white" if k < 0.45 else "ink")
    for (a, b) in MARK:
        c.circle((a + 0.5, b + 0.5), 0.44, color="ink", width=style.VECTOR)
    for a in range(-R, R + 1):
        c.label((a + 0.5, -R - 0.05), str(a), pos="below", size="tiny", color="muted")
    for b in range(-R, R + 1):
        c.label((-R - 0.05, b + 0.5), str(b), pos="left", size="tiny", color="muted")
    c.label((R + 1.1, -R - 0.05), "a", pos="below", size="scriptsize", color="muted")
    c.label((-R - 0.05, R + 1.25), "b", pos="left", size="scriptsize", color="muted")
