"""P1, Chapter 7, fig:jd-joint-density-surface. The joint density of two independent standard normal variables.

The surface z = exp(-(x^2 + y^2)/2) / (2 pi) over [-3, 3]^2, drawn as a mesh of 24 x 24 patches in depth order,
seen from the azimuth 35 degrees and the elevation 28 degrees. The patches over the square (0, 1] x (0, 1] are dark:
the volume under them is (Phi(1) - 1/2)^2, about 0.1165, which the program checks against a midpoint sum.
"""

import math

from mhb.figlib import FULL, figure, style, tint

N, LO, HI = 24, -3.0, 3.0
STEP = (HI - LO) / N
ZS = 14.0                      # the vertical scale of the drawing
AZ, EL = math.radians(35), math.radians(28)
D = (math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL))
E1 = (-math.sin(AZ), math.cos(AZ), 0.0)
E2 = (-math.sin(EL) * math.cos(AZ), -math.sin(EL) * math.sin(AZ), math.cos(EL))


def f(x, y):
    return math.exp(-(x * x + y * y) / 2) / (2 * math.pi)


def proj(x, y, z):
    p = (x, y, z * ZS)
    return (sum(a * b for a, b in zip(p, E1)), sum(a * b for a, b in zip(p, E2)))


def depth(x, y, z):
    return x * D[0] + y * D[1] + z * ZS * D[2]


PHI1 = 0.5 * (1 + math.erf(1 / math.sqrt(2)))
VOL = (PHI1 - 0.5) ** 2
M = 400
SUM = sum(f((i + 0.5) / M, (j + 0.5) / M) for i in range(M) for j in range(M)) / M ** 2
assert abs(VOL - 0.1165) < 1e-4 and abs(SUM - VOL) < 1e-5

PATCHES = []
for i in range(N):
    for j in range(N):
        x0, y0 = LO + i * STEP, LO + j * STEP
        corners = [(x0, y0), (x0 + STEP, y0), (x0 + STEP, y0 + STEP), (x0, y0 + STEP)]
        pts = [(x, y, f(x, y)) for x, y in corners]
        mid = (x0 + STEP / 2, y0 + STEP / 2)
        dark = 0 <= x0 and x0 + STEP <= 1 + 1e-9 and 0 <= y0 and y0 + STEP <= 1 + 1e-9
        PATCHES.append((depth(mid[0], mid[1], f(*mid)), pts, f(*mid), dark))
PATCHES.sort(key=lambda t: t[0])
assert sum(p[3] for p in PATCHES) == 16

ALT = ("A bell shaped surface over a square floor, highest at the centre and flat near the edges. A small block of "
       "patches next to the peak, over the square from 0 to 1 in both coordinates, is dark.")


@figure("p1-joint-density-surface", size=(FULL * 0.85, 2.6), aspect="equal", alt=ALT)
def surface(c):
    floor = [proj(LO, LO, 0), proj(HI, LO, 0), proj(HI, HI, 0), proj(LO, HI, 0)]
    c.polygon(floor, color="muted", width=style.GRID)
    for _, pts, z, dark in PATCHES:
        if dark:
            fill = tint("accent", 0.05)
        else:
            fill = tint("accent", 0.92 - 0.5 * z / f(0, 0))
        c.polygon([proj(*p) for p in pts], fill=fill, color="muted", width=0.15)
    c.label(proj(HI + 0.3, 0, 0), "x", pos="below")
    c.label(proj(0, HI + 0.3, 0), "y", pos="below")
    c.label(proj(HI, LO, 0), "3", pos="below", size="footnotesize")
    c.label(proj(LO, HI, 0), "3", pos="below", size="footnotesize")
