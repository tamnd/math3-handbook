"""P5, Chapter 9, fig:ccth-polar. The sorted numbers Z_n(i) for the erasure channel with the chance 0.5.

One step turns z into 2z - z^2 and z^2. The program checks the mean 0.5 of all numbers and that the share of the numbers
between 0.1 and 0.9 becomes smaller from panel to panel. At most 300 points of a curve are drawn.
"""

import numpy as np

from mhb.figlib import FULL, figure

DEPTH = (4, 8, 12)


def numbers(n):
    z = np.array([0.5])
    for _ in range(n):
        z = np.stack([2 * z - z * z, z * z], axis=1).ravel()
    return np.sort(z)


Z = {n: numbers(n) for n in DEPTH}
MIDDLE = [float(np.mean((Z[n] > 0.1) & (Z[n] < 0.9))) for n in DEPTH]
assert all(np.isclose(Z[n].mean(), 0.5) for n in DEPTH) and MIDDLE[0] > MIDDLE[1] > MIDDLE[2]

ALT = ("Three panels with the share of the places from 0 to 1 on the horizontal axis and the number Z from 0 to 1 on the "
       "vertical axis. Each panel has a rising curve and a dashed vertical line at 0.5. For n = 4 there are 16 points on "
       "a gentle S-shaped curve. For n = 8 the curve is steeper in the middle and flat at both ends. For n = 12 it is "
       "nearly a jump from 0 to 1 near the dashed line. The share of numbers between 0.1 and 0.9 is A, B and D.")
for name, m in zip((" A,", " B ", " D."), MIDDLE):
    ALT = ALT.replace(name, name[0] + f"{m:.2f}" + name[2:])


@figure("p5-ccth-polar", size=(FULL, 1.9), panels=3, alt=ALT)
def polar(a, b, d):
    for c, n in zip((a, b, d), DEPTH):
        z = Z[n]
        share = (np.arange(len(z)) + 0.5) / len(z)
        c.axes(0, 1, 0, 1, xlabel="", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], origin=(0, 0), over=0.08, zero="0")
        c.segment((0.5, 0), (0.5, 1), color="ink", width=0.7, dash="dashed")
        keep = np.unique(np.linspace(0, len(z) - 1, 300).astype(int))
        c.polyline(list(zip(share[keep], z[keep])), color="accent", width=1.2)
        if n == 4:
            for p in zip(share, z):
                c.point(p, color="accent", r=1.5)
        c.caption = f"$n = {n}$"
