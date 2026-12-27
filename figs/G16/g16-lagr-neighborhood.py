"""G16, Chapter 4, fig:lagr-neighborhood. A neighborhood of a circle in the plane, from the cotangent bundle.

The map (t, p) -> sqrt((a + p) / pi) e^(-2 pi i t) for a = 1 and |p| <= 1/2, with a grid of 12 by 6 cells. The program
asserts that the map keeps the area with its sign, and that each cell and its image have the area 1/72.
"""

import math

import numpy as np

from mhb.figlib import figure, style

a0 = 1.0
NT, NP = 12, 6


def Phi(t, p):
    z = np.sqrt((a0 + p) / math.pi) * np.exp(-2j * math.pi * np.asarray(t))
    return np.stack([z.real, z.imag], axis=-1)


rng = np.random.default_rng(4)
for t, p in zip(rng.uniform(0, 1, 20), rng.uniform(-0.5, 0.5, 20)):
    e = 1e-6
    u, v = (Phi(t + e, p) - Phi(t - e, p)) / (2 * e), (Phi(t, p + e) - Phi(t, p - e)) / (2 * e)
    assert math.isclose(u[0] * v[1] - u[1] * v[0], 1, abs_tol=1e-7)


def edge(t0, t1, p0, p1, n=60):
    x = np.linspace(0, 1, n, endpoint=False)
    o = 0 * x
    return (np.concatenate([t0 + (t1 - t0) * x, o + t1, t1 + (t0 - t1) * x, o + t0]),
            np.concatenate([o + p0, p0 + (p1 - p0) * x, o + p1, p1 + (p0 - p1) * x]))


def area(z):
    x, y = np.moveaxis(z, -1, 0)
    return float(np.sum(x * np.roll(y, -1) - y * np.roll(x, -1)) / 2)


for i in range(NT):
    for j in range(NP):
        c = Phi(*edge(i / NT, (i + 1) / NT, -0.5 + j / NP, -0.5 + (j + 1) / NP, 400))
        assert math.isclose(area(c), 1 / (NT * NP), rel_tol=1e-4)
CELL = edge(2 / NT, 3 / NT, -0.5 + 4 / NP, -0.5 + 5 / NP)

ALT = ("On the left a square with a grid of twelve columns and six rows. The horizontal line in its middle is "
       "thick, and one cell above it is shaded. On the right a ring with a thick circle inside it, cut by circles "
       "and by radial lines. The cells of the ring are thinner near the outer circle, and one cell outside the "
       "thick circle is shaded.")


@figure("g16-lagr-neighborhood", size=(5.0, 2.45), panels=2, alt=ALT)
def neighborhood(a, b):
    a.region(np.stack(CELL, axis=1), color="accent", k=0.35)
    b.region(Phi(*CELL), color="accent", k=0.35)
    for i in range(NT + 1):
        t = i / NT
        a.segment((t, -0.5), (t, 0.5), color="muted", width=style.GRID)
        if i < NT:
            b.segment(Phi(t, -0.5), Phi(t, 0.5), color="muted", width=style.GRID)
    for j in range(NP + 1):
        p = -0.5 + j / NP
        r = math.sqrt((a0 + p) / math.pi)
        end = j in (0, NP)
        mid = 2 * j == NP
        col, w = ("accent", 1.6) if mid else ("ink", style.VECTOR) if end else ("muted", style.GRID)
        a.segment((0, p), (1, p), color=col, width=w)
        b.circle((0, 0), r, color=col, width=w)
    for t in (0, 1):
        a.segment((t, -0.5), (t, 0.5), color="ink", width=style.VECTOR, dash="dashed")
        a.label((t, -0.5), str(t), pos="below", size="footnotesize")
    a.label((0.5, -0.5), "t", pos="below", size="footnotesize")
    for p, s in ((-0.5, r"-\frac a2"), (0, "0"), (0.5, r"\frac a2")):
        a.label((0, p), s, pos="left", size="footnotesize")
    b.point((0, 0), "0", pos="right", r=1.4, size="footnotesize")
    a.caption = "a part of the cotangent bundle"
    b.caption = "its image in the plane"
