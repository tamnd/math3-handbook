"""G8, Chapter 11, fig:rsym-table.

A dot for each symmetric space of the table in Section 11.7 with dimension at most 24, at (dimension, rank). The families are
the spheres S^n with n >= 2, CP^n with n >= 2, the oriented p-planes in R^(p+q) with 2 <= p <= q, the groups SU(n) with n >= 2 and
SU(n)/SO(n) with n >= 2. Each family has its own small shift in the vertical direction.

The program computes the dimension of SU(n) and SU(n)/SO(n) as differences of dimensions of groups.
"""

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

N = 24
so = [n * (n - 1) // 2 for n in range(40)]
su = [n * n - 1 for n in range(40)]
SPH = [(n, 1) for n in range(2, N + 1)]
CPN = [(su[n + 1] - n * n, 1) for n in range(2, N // 2 + 1)]
GRA = [(so[p + q] - so[p] - so[q], p) for p in range(2, 5) for q in range(p, 13) if p * q <= N]
GRP = [(su[n], n - 1) for n in range(2, 6)]
SPD = [(su[n] - so[n], n - 1) for n in range(2, 7)]
assert CPN == [(2 * n, 1) for n in range(2, 13)] and len(GRA) == 11 + 6 + 3
assert SPD == [((n - 1) * (n + 2) // 2, n - 1) for n in range(2, 7)] and all(d <= N for d, _ in SPD + GRP)
FAMILIES = [(SPH, -0.22, "ink", True, "S^n"), (CPN, 0.0, "muted", False, r"\mathbb{C}P^n"),
            (GRA, -0.1, "series1", False, r"\mathrm{SO}(p + q)/(\mathrm{SO}(p) \times \mathrm{SO}(q))"),
            (GRP, 0.12, "series2", False, r"\mathrm{SU}(n)"),
            (SPD, 0.3, "series3", False, r"\mathrm{SU}(n)/\mathrm{SO}(n)")]
ALT = ("A plot with the dimension from 0 to 24 on the horizontal axis and the rank from 1 to 5 on the vertical axis. The row of rank 1 has "
       "a dot at each dimension from 2. Rows of higher rank have fewer dots and start at a larger dimension.")


@figure("g8-rsym-table", size=(FULL, 2.6), alt=ALT)
def picture(ax):
    p = Plot(ax, (0, 25), (0.5, 5.5), xlabel=r"\dim M", ylabel=r"\mathrm{rank}\,M",
             xticks=[(d, str(d)) for d in range(0, 25, 4)], yticks=[(r, str(r)) for r in range(1, 6)], W=9.0, H=3.4)
    for r in range(1, 5):
        p.path([(0 if r < 3 else 8.4, r + 0.5), (25, r + 0.5)], color="light", width=0.4)
    for pts, shift, col, hollow, _ in FAMILIES:
        for d, r in pts:
            p.dot((d, r + shift), color=col, hollow=hollow, r=1.9)
    for i, (_, _, col, hollow, name) in enumerate(FAMILIES):
        y = 5.15 - 0.42 * i
        p.dot((0.9, y), color=col, hollow=hollow, r=1.9)
        p.label((0.9, y), name, pos="right", gap=5)
