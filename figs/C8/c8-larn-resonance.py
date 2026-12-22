"""C8, Chapter 10, fig:larn-resonance. Resonant tori of a nondegenerate system.

E = I1 + (3/2) I2 - (I1^2 + I2^2)/8 has the frequencies nu = (1 - I1/4, 3/2 - I2/4). The tori with nu_2/nu_1 = a/b lie
on the line through (4, 6) with the slope a/b. The program asserts this on each drawn line by central differences of E.
"""

import math

import numpy as np

from mhb.figlib import figure, style

BOX = (3.0, 4.0)


def energy(x, y):
    return x + 1.5 * y - (x * x + y * y) / 8


def nu(x, y, h=1e-3):
    return ((energy(x + h, y) - energy(x - h, y)) / (2 * h), (energy(x, y + h) - energy(x, y - h)) / (2 * h))


LINES = []
for i in range(1, 7):
    for j in range(1, 7):
        if math.gcd(i, j) != 1:
            continue
        k = i / j
        pts = [(x, 6 - k * (4 - x)) for x in np.linspace(0, BOX[0], 3001)]
        pts = [p for p in pts if 0 <= p[1] <= BOX[1]]
        if len(pts) < 2:
            continue
        p, q = pts[0], pts[-1]
        for u, v in (nu(*p), nu(*q)):
            assert abs(v / u - k) < 1e-8
        w = 1.6 if i + j <= 3 else style.CURVE if i + j <= 5 else style.VECTOR if i + j <= 7 else style.CTRL
        LINES.append((i, j, p, q, w))
assert (2, 1) in [ln[:2] for ln in LINES] and (3, 2) in [ln[:2] for ln in LINES]

ALT = ("Left: the plane of the actions I1 and I2 with a rectangle, crossed by about a dozen lines that would meet at a "
       "point beyond the upper right corner; a few of them are thick. Right: the plane of the frequencies with the "
       "image rectangle, crossed by the images, which are parts of lines through the origin.")


@figure("c8-larn-resonance", size=(5.2, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def resonance(a, b):
    a.axes(0, 3.3, 0, 4.4, xlabel="I_1", ylabel="I_2", xticks=(1, 2, 3), yticks=(1, 2, 3, 4), zero="0")
    b.axes(0, 1.15, 0, 1.7, xlabel=r"\nu_1", ylabel=r"\nu_2", xticks=(0.5, 1), yticks=(0.5, 1, 1.5), zero="0")
    x, y = BOX
    a.path([(0, 0), (x, 0), (x, y), (0, y)], color="muted", width=style.CTRL, closed=True)
    b.path([nu(*p) for p in ((0, 0), (x, 0), (x, y), (0, y))], color="muted", width=style.CTRL, closed=True)
    for i, j, p, q, w in LINES:
        a.segment(p, q, color="accent", width=w)
        n, m = nu(*p), nu(*q)
        b.segment((0, 0), min(n, m), color="light", width=style.CONSTR)
        b.segment(n, m, color="accent", width=w)
    for i, j, p, q, w in LINES:
        if (i, j) in ((1, 1), (2, 1), (3, 2), (3, 1)):
            n = max(nu(*p), nu(*q))
            if n[0] > 0.999:
                b.label(n, str(i // j) if j == 1 else rf"{i}/{j}", pos="right", gap=3)
            else:
                b.label(n, str(i // j) if j == 1 else rf"{i}/{j}", pos="above", gap=3)
