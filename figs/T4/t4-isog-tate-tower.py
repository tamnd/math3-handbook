"""T4, Chapter 9, fig:isog-tate-tower.

The tower E[2] <- E[4] <- E[8] behind the Tate module T_2(E), drawn as the groups (Z/2)^2, (Z/4)^2 and (Z/8)^2:
4, 16 and 64 dots in square grids, with (a, b) standing for aP + bQ for a basis P, Q of E[2^k]. Each arrow is
multiplication by 2, which maps E[2^(k+1)] onto E[2^k]. In each grid the four points with a and b in {0, 2^(k-1)}
are tinted: they form the subgroup E[2] inside E[2^k], the kernel of the arrow that leaves the grid.

The method: in the coordinates (a, b) of compatible bases the arrow is reduction modulo 2^k. The program checks
that it is onto, that its kernel is the set of tinted points, and that each grid has 4 tinted points.
"""

from mhb.figlib import figure

SIZES = [2, 4, 8]
for n in SIZES[:2]:
    # with bases P_k, P_(k+1) and 2 P_(k+1) = P_k, the map 2 sends a P_(k+1) + b Q_(k+1) to a P_k + b Q_k
    img = {(a % n, b % n) for a in range(2 * n) for b in range(2 * n)}
    assert len(img) == n * n
    ker = [(a, b) for a in range(2 * n) for b in range(2 * n) if a % n == 0 == b % n]
    assert ker == [(a, b) for a in (0, n) for b in (0, n)]
for n in SIZES:
    assert len([(a, b) for a in range(n) for b in range(n) if a % (n // 2) == 0 == b % (n // 2)]) == 4

ALT = ("Three square grids of dots from left to right: 2 by 2, 4 by 4 and 8 by 8, labelled E[2], E[4] and E[8]. "
       "Arrows labelled 2 point from the 8 by 8 grid to the 4 by 4 grid and from the 4 by 4 grid to the 2 by 2 "
       "grid. In each grid four dots, spaced evenly, are tinted: the points of order dividing 2.")


@figure("t4-isog-tate-tower", size=(4.6, 1.9), aspect="equal", alt=ALT)
def tower(c):
    c.view(-0.3, 9.9, -0.9, 3.4)
    x0 = {2: 0.0, 4: 2.4, 8: 5.6}
    width = {2: 1.0, 4: 2.0, 8: 3.2}
    for n in SIZES:
        step = width[n] / (n - 1) if n > 1 else 0
        r = {2: 2.2, 4: 1.8, 8: 1.2}[n]
        for a in range(n):
            for b in range(n):
                mark = a % (n // 2) == 0 and b % (n // 2) == 0
                c.point((x0[n] + a * step, b * step), color="series1" if mark else "ink", r=r * (1.3 if mark else 1))
        c.label((x0[n] + width[n] / 2, -0.55), f"E[{n}]", pos="center", size="small")
    c.arrow((5.35, 1.0), (4.65, 1.0), width=0.6, label="2", at=0.5, pos="above")
    c.arrow((2.15, 0.5), (1.25, 0.5), width=0.6, label="2", at=0.5, pos="above")
