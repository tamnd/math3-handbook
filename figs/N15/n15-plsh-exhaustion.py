"""N15, Chapter 4, fig:plsh-exhaustion. Level lines of |z|^2 - log d(z) in a disc with a hole.

The program checks on a grid that the sublevel sets stay away from the boundary by at least exp(-c).
"""

import numpy as np

from mhb.figlib import figure, tint

LEVELS = (0.5, 1.5, 3.0, 5.0)


def dist(x, y):
    return np.minimum(2 - np.hypot(x, y), np.hypot(x - 1, y) - 0.5)


G = np.linspace(-2, 2, 801)
X, Y = np.meshgrid(G, G)
D = dist(X, Y)
p = np.where(D > 0, X ** 2 + Y ** 2 - np.log(np.maximum(D, 1e-12)), 20.0)
for c in LEVELS:
    assert D[p <= c].min() >= np.exp(-c) - 1e-9
gaps = [2 - np.abs(X[(p <= c)]).max() for c in LEVELS]
assert np.all(np.diff(gaps) < 0)
P = np.minimum(p, 9.0)


def level_lines(c):
    """The closed level lines of P for the number c, by linear interpolation on the edges of the grid cells."""
    up = P >= c
    links = {}
    mixed = (up[:-1, :-1] != up[1:, :-1]) | (up[:-1, :-1] != up[:-1, 1:]) | (up[:-1, :-1] != up[1:, 1:])
    for i, j in zip(*np.nonzero(mixed)):
        corners = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
        cut = [frozenset((m, n)) for m, n in zip(corners, corners[1:] + corners[:1]) if up[m] != up[n]]
        assert len(cut) == 2
        links.setdefault(cut[0], []).append(cut[1])
        links.setdefault(cut[1], []).append(cut[0])
    assert all(len(k) == 2 for k in links.values())
    out, seen = [], set()
    for first in links:
        if first in seen:
            continue
        chain, edge = [], first
        while edge is not None:
            seen.add(edge)
            m, n = sorted(edge)
            t = (c - P[m]) / (P[n] - P[m])
            chain.append((G[m[1]] + t * (G[n[1]] - G[m[1]]), G[m[0]] + t * (G[n[0]] - G[m[0]])))
            edge = next((k for k in links[edge] if k not in seen), None)
        out.append(np.array(chain))
    return out


LINES = [level_lines(c) for c in LEVELS]
assert [len(k) for k in LINES] == [1, 1, 1, 2]


def crossing(c, angle, start=(-0.5, 0.0)):
    """The first point on the ray from start at which the function reaches c."""
    r = np.linspace(0, 2, 20001)
    x, y = start[0] + r * np.cos(angle), start[1] + r * np.sin(angle)
    d = dist(x, y)
    f = np.where(d > 0, x ** 2 + y ** 2 - np.log(np.maximum(d, 1e-12)), 20.0)
    k = int(np.argmax(f >= c))
    return x[k], y[k]


ALT = ("A disc of radius 2 with a round hole of radius 1/2 around the point 1. Four level lines lie in the region "
       "between the two circles, with the numbers 0.5, 1.5, 3 and 5. The line for 0.5 is a small closed curve on the "
       "left of the hole. The next two are larger and bend around the hole without closing around it. For 5 there are "
       "two closed curves, one near the outer circle and one near the hole.")


@figure("n15-plsh-exhaustion", size=(2.9, 2.9), alt=ALT)
def exhaustion(c):
    c.view(-2.1, 2.1, -2.1, 2.1)
    c.circle((0, 0), 2, color=None, fill=tint("accent", 0.84), layer=1)
    c.circle((1, 0), 0.5, color=None, fill="white", layer=1)
    c.circle((0, 0), 2, color="ink", width=0.9)
    c.circle((1, 0), 0.5, color="ink", width=0.9)
    for level, lines in zip(LEVELS, LINES):
        for line in lines:
            c.path(line[::3] if len(line) > 60 else line, color="accent", width=0.9, closed=True)
        c.label(crossing(level, np.radians(125)), f"{level:g}", pos="center", size="footnotesize", halo=True)
    c.point((1, 0), r=1.4)
    c.label((1, 0), "1", pos="below", size="footnotesize")
