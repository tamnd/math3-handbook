"""N24, Chapter 12, fig:nyst-multipole. 100 charges in the unit disc, and the error of their multipole expansion with p = 10.

The charges come from the generator of examples/N24/abel with the seed 1: a point in the square, kept if it is in the disc,
and then its charge. The error is |sum q_j Log(1 - z_j/z) - sum a_k z^(-k)|. The cells have the side 1/14.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def noise(state):
    while True:
        state = state * 48271 % 2147483647
        yield 2 * state / 2147483647 - 1


_r = noise(1)
Z, Q = [], []
while len(Z) < 100:
    _w = complex(next(_r), next(_r))
    if abs(_w) < 1:
        Z.append(_w)
        Q.append(next(_r))
Z, Q = np.array(Z), np.array(Q)
assert abs(np.abs(Q).sum() - 48.8633) < 1e-4 and abs(Q.sum() + 2.67051) < 1e-5
P = 10
A = [-(Q * Z ** k).sum() / k for k in range(1, P + 1)]


def error(w):
    # each logarithm is in the disc |1 - s| < 1, so the principal value is right for |w| > 1
    return abs((Q * np.log(1 - Z / w)).sum() - sum(a * w ** -(k + 1) for k, a in enumerate(A)))


MAX2 = max(error(2 * np.exp(2j * math.pi * i / 720)) for i in range(720))
assert 1.3e-4 < MAX2 <= 1.4e-4, MAX2
H, L = 1 / 14, 3.0
STEPS = (1e-2, 1e-4, 1e-6)
SHADE = (0.35, 0.62, 0.85)


def level(e):
    return next((k for k, s in enumerate(STEPS) if e > s), len(STEPS))


_n = round(L / H)
ROWS = []
for _j in range(-_n, _n):
    _row = []
    for _i in range(-_n, _n):
        _w = complex((_i + 0.5) * H, (_j + 0.5) * H)
        if 0.9 < abs(_w) <= 1:
            _w *= 1.001 / abs(_w)
        _row.append((_i, level(error(_w)) if abs(_w) > 1 else 9))
    ROWS.append((_j, _row))
assert {k for _, r in ROWS for _, k in r} == {0, 1, 2, 3, 9}

ALT = ("A disc in the middle of a square, with 100 filled and hollow dots in it. Outside the disc the shade is dark at the "
       "circle and becomes lighter in uneven rings, down to white in the corners. A dashed circle with twice the radius runs "
       "near the border of the two lighter shades.")


@figure("n24-nyst-multipole", size=(FULL * 0.62, 3.1), alt=ALT)
def multipole(c):
    c.view(-L, L, -L, L)
    for j, row in ROWS:
        k = 0
        while k < len(row):
            m = k
            while m + 1 < len(row) and row[m + 1][1] == row[k][1]:
                m += 1
            lev = row[k][1]
            if lev < len(SHADE):
                x0, x1, y0 = row[k][0] * H, (row[m][0] + 1) * H, j * H
                c.polygon([(x0, y0), (x1, y0), (x1, y0 + 1.05 * H), (x0, y0 + 1.05 * H)], fill=tint("accent", SHADE[lev]), color=None)
            k = m + 1
    c.circle((0, 0), 1, color="ink", width=1.0, fill="white")
    c.circle((0, 0), 2, color="ink", width=0.8, dash="dashed")
    for z, q in zip(Z, Q):
        c.point((z.real, z.imag), color="ink", hollow=bool(q < 0), r=1.2)
    c.polygon([(-L, -L), (L, -L), (L, L), (-L, L)], color="muted", width=0.5)
