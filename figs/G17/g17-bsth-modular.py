r"""G17, Chapter 6, fig:bsth-modular.

The tree of basis pairs and basis triples of Z^2. A matrix g with the columns v, w gives the triple {v, w, v + w} the place
g(rho) and the pair {v, w} the place g(i) in the upper half-plane, rho = exp(i pi / 3). A map to the disc sends rho to 0.
"""

import cmath
import math

from mhb.figlib import figure

RHO = cmath.exp(1j * math.pi / 3)


def disc(z):
    return (z - RHO) / (z - RHO.conjugate()) * cmath.exp(1j * math.radians(-30))


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def norm(v):
    return v if v[1] > 0 or (v[1] == 0 and v[0] > 0) else (-v[0], -v[1])


def place(v, w, z):
    if det(v, w) == -1:
        w = (-w[0], -w[1])
    assert det(v, w) == 1
    return disc((v[0] * z + w[0]) / (v[1] * z + w[1]))


def triple_place(t):
    v, w, _ = sorted(t)
    if det(v, w) == -1:
        v, w = w, v
    if norm((v[0] + w[0], v[1] + w[1])) not in t:
        v, w = w, (-v[0], -v[1])
    assert norm((v[0] + w[0], v[1] + w[1])) in t and det(v, w) == 1
    return disc((v[0] * RHO + w[0]) / (v[1] * RHO + w[1]))


START = frozenset({(1, 0), (0, 1), (1, 1)})
DEPTH = {START: 0}
PAIRS, AGE = {}, {v: 0 for v in START}
todo = [START]
while todo:
    t = todo.pop(0)
    for v in t:
        x, y = sorted(t - {v})
        pair = frozenset({x, y})
        other = [n for n in (norm((x[0] + y[0], x[1] + y[1])), norm((x[0] - y[0], x[1] - y[1]))) if n != v]
        assert len(other) == 1
        new = pair | set(other)
        PAIRS.setdefault(pair, set()).update({t, new})
        if new not in DEPTH and DEPTH[t] < 5:
            DEPTH[new] = DEPTH[t] + 1
            AGE.setdefault(other[0], DEPTH[new])
            todo.append(new)
assert [sum(d == k for d in DEPTH.values()) for k in range(6)] == [1, 3, 6, 12, 24, 48]
assert all(len(s) == 2 for s in PAIRS.values())
assert abs(triple_place(START)) < 1e-12

ALT = ("A tree in a round region. Each filled dot has three edges, and on each edge is a small square. The tree cuts the plane "
       "into regions with pairs of numbers as names. Around the middle dot are the regions 1, 0 and 0, 1 and 1, 1. Next to "
       "these are the regions 2, 1 and 1, 2 and minus 1, 1.")


@figure("g17-bsth-modular", size=(5.08, 3.5), alt=ALT)
def modular(c):
    c.view(-1.66, 1.66, -1.14, 1.14)

    def xy(z):
        return (z.real, z.imag)

    for pair, ends in PAIRS.items():
        near = [t for t in ends if t in DEPTH]
        depth = min(DEPTH[t] for t in near)
        x, y = sorted(pair)
        m = place(x, y, 1j)
        for t in near:
            c.path([xy(triple_place(t)), xy(m)], color="ink", width=[1.3, 1.1, 0.9, 0.7, 0.5, 0.4][depth])
        if depth < 4:
            h = [0.024, 0.02, 0.014, 0.009][depth]
            q = xy(m)
            c.path([(q[0] - h, q[1] - h), (q[0] + h, q[1] - h), (q[0] + h, q[1] + h), (q[0] - h, q[1] + h)], closed=True,
                   fill="white", color="ink", width=0.6, layer=2)
    for t, d in DEPTH.items():
        if d < 5:
            c.point(xy(triple_place(t)), color="ink", r=[2.6, 2.3, 1.7, 1.2, 0.8][d])
    for v, age in AGE.items():
        if age > 3:
            continue
        cusp = disc(v[0] / v[1]) if v[1] else disc(1e9)
        r = [0.5, 0.84, 1.0, 1.07][age]
        c.label(xy(cusp / abs(cusp) * r), f"{v[0]}, {v[1]}", pos="center", size=["", "", "footnotesize", "scriptsize"][age],
                color="accent")
