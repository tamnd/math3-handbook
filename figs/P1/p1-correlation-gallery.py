"""P1, Chapter 7, fig:jd-correlation-gallery. Scatter plots for five correlations.

For rho in (-0.9, -0.5, 0, 0.5, 0.9), 200 pairs X = Z1, Y = rho Z1 + sqrt(1 - rho^2) Z2 with independent standard
normal Z1, Z2 from one seed, in the window [-3, 3]^2. The program checks that each sample correlation is within 0.1
of rho.
"""

import math
import random

from mhb.figlib import FULL, figure, style

RHOS = [-0.9, -0.5, 0.0, 0.5, 0.9]
rng = random.Random(5)
Z = [(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(200)]


def cloud(rho):
    s = math.sqrt(1 - rho * rho)
    return [(z1, rho * z1 + s * z2) for z1, z2 in Z]


def corr(pts):
    n = len(pts)
    mx = sum(x for x, _ in pts) / n
    my = sum(y for _, y in pts) / n
    sxy = sum((x - mx) * (y - my) for x, y in pts)
    sxx = sum((x - mx) ** 2 for x, _ in pts)
    syy = sum((y - my) ** 2 for _, y in pts)
    return sxy / math.sqrt(sxx * syy)


CLOUDS = [cloud(r) for r in RHOS]
for r, pts in zip(RHOS, CLOUDS):
    assert abs(corr(pts) - r) < 0.1, (r, corr(pts))

ALT = ("Five square panels of 200 dots each. From left to right the cloud goes from a thin band falling to the "
       "right, through a wider falling cloud, a round cloud, a wider rising cloud, to a thin band rising to the right.")


@figure("p1-correlation-gallery", size=(FULL, 1.35), panels=5, alt=ALT)
def gallery(*cs):
    for c, r, pts in zip(cs, RHOS, CLOUDS):
        c.view(-3.2, 3.2, -3.2, 3.2)
        c.polygon([(-3.2, -3.2), (3.2, -3.2), (3.2, 3.2), (-3.2, 3.2)], color="muted", width=style.GRID)
        for p in pts:
            if max(abs(p[0]), abs(p[1])) < 3.15:
                c.point(p, r=0.6, color="accent")
        c.caption = rf"$\rho = {r:g}$"
