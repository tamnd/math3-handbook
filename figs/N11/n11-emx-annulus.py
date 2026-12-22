"""N11, Chapter 5, fig:emx-annulus. Two positive solutions of -Delta u = u^3 in the annulus 1 < |x| < 2.

A polar grid with 60 intervals in r and 256 in theta. The iteration solves -Delta v = u^3 and divides v by its norm in
L^4 again and again. A radial start leads to a radial solution. A start with one peak leads to one with one peak. The
program checks the residual of both, the largest values 3.696 and 5.384, and that the second depends on theta.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NR, NT = 60, 256
H, DT = 1 / NR, 2 * math.pi / NT
R = 1 + H * np.arange(1, NR)
UP, LO = (R + H / 2) / (R * H * H), (R - H / 2) / (R * H * H)
SECOND = np.diag(UP + LO) - np.diag(UP[:-1], 1) - np.diag(LO[1:], -1)
INV = np.array([np.linalg.inv(SECOND + np.diag((2 - 2 * math.cos(m * DT)) / (DT * R) ** 2)) for m in range(NT // 2 + 1)])
WEIGHT = R[:, None] * H * DT


def solve(f):
    return np.fft.irfft(np.einsum("mij,jm->im", INV, np.fft.rfft(f, axis=1)), NT, axis=1)


def positive(u):
    for _ in range(4000):
        v = solve(u ** 3)
        v /= (v ** 4 * WEIGHT).sum() ** 0.25
        change, u = abs(v - u).max(), v
        if change < 1e-11:
            break
    u = u * math.sqrt((u * u).sum() / (u * solve(u ** 3)).sum())
    assert abs(solve(u ** 3) - u).max() < 1e-7 and u.min() > 0
    return u


ARCH = np.sin(np.pi * (R - 1))[:, None]
RADIAL = positive(ARCH * np.ones(NT))
PEAK = positive(ARCH * (1 + np.cos(DT * np.arange(NT))) ** 4)
assert abs(RADIAL.max() - 3.696) < 2e-3 and np.ptp(RADIAL, axis=1).max() < 1e-7
assert abs(PEAK.max() - 5.384) < 2e-3 and PEAK.max(axis=0).min() < 0.1


def crossings(u, c):
    """For each angle, the radii where the profile crosses the level c from below and from above, or None."""
    full = np.vstack([np.zeros(NT), u, np.zeros(NT)])
    out = []
    for j in range(NT):
        p = full[:, j]
        if p.max() <= c:
            out.append(None)
            continue
        above = np.nonzero(p > c)[0]
        i, k = above[0], above[-1]
        out.append((1 + H * (i - (p[i] - c) / (p[i] - p[i - 1])), 1 + H * (k + (p[k] - c) / (p[k] - p[k + 1]))))
    return out


def curves(u, c):
    """The level line u = c for a solution above c in each direction: two closed curves."""
    at = crossings(u, c)
    here = [j for j in range(-NT // 2, NT // 2) if at[j % NT]]
    inner = [(at[j % NT][0], j * DT) for j in here]
    outer = [(at[j % NT][1], j * DT) for j in here]
    parts = [inner + inner[:1], outer + outer[:1]]
    return [[(r * math.cos(t), r * math.sin(t)) for r, t in part] for part in parts]


FINE = np.fft.irfft(np.fft.rfft(np.vstack([np.zeros(NT), PEAK, np.zeros(NT)]), axis=1) * 8, 8 * NT, axis=1)


def value(x, y):
    """The solution PEAK at a point of the ring, linear between the radii and between 2048 angles."""
    s, t = (math.hypot(x, y) - 1) / H, (math.atan2(y, x) % (2 * math.pi)) / DT * 8
    i, j = math.floor(s), math.floor(t)
    if not 0 <= i < len(FINE) - 1:
        return 0.0
    a, b = s - i, t - j
    row = [(1 - b) * FINE[m, j % (8 * NT)] + b * FINE[m, (j + 1) % (8 * NT)] for m in (i, i + 1)]
    return (1 - a) * row[0] + a * row[1]


def around(c):
    """The level line PEAK = c, a closed curve around the maximum, found by bisection on 120 rays."""
    i, j = np.unravel_index(PEAK.argmax(), PEAK.shape)
    x, y = R[i] * math.cos(j * DT), R[i] * math.sin(j * DT)
    out = []
    for m in range(121):
        dx, dy = math.cos(m * math.pi / 60), math.sin(m * math.pi / 60)
        s = 0.0
        while value(x + s * dx, y + s * dy) > c:
            s += 0.01
        lo, hi = s - 0.01, s
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if value(x + mid * dx, y + mid * dy) > c else (lo, mid)
        out.append((x + lo * dx, y + lo * dy))
    return out


ALT = ("Two copies of a ring between the circles with the radii 1 and 2. (a) The level lines are circles around the "
       "hole. (b) The level lines are closed curves around one point on the right side of the ring, and the rest of the"
       " ring has none.")


@figure("n11-emx-annulus", size=(FULL * 0.85, 2.4), panels=2, share=False, aspect="equal", alt=ALT)
def draw(one, two):
    circle = [(math.cos(math.pi * i / 60), math.sin(math.pi * i / 60)) for i in range(121)]
    for c, u in ((one, RADIAL), (two, PEAK)):
        c.view(-2.1, 2.1, -2.1, 2.1)
        c.polygon([(2 * x, 2 * y) for x, y in circle], fill="light!35", color="light!35", width=0.2, layer=0)
        c.polygon(circle, fill="white", color="white", width=0.2, layer=1)
        for s in (1, 2):
            c.path([(s * x, s * y) for x, y in circle], color="ink", width=1.2)
        for q in (0.2, 0.4, 0.6, 0.8):
            level = q * float(u.max())
            for part in curves(u, level) if u is RADIAL else [around(level)]:
                c.path(part, color="accent", width=0.9)
