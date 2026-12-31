"""F11, Chapter 12, fig:hlea-horn. The three horns of dimension 2 in the nerve of a groupoid.

Three triangles with the vertices 0, 1 and 2. In each one the two edges at the vertex k are solid and given, and the
edge opposite to k is dashed, with the formula of its arrow. The program checks in the group S_3 that each formula gives
the only element that completes the triangle, for all pairs of given elements.
"""

from itertools import permutations

import numpy as np

from mhb.figlib import figure

G = list(permutations(range(3)))


def mul(g, h):                              # first h, then g
    return tuple(g[h[i]] for i in range(3))


def inv(g):
    return next(h for h in G if mul(g, h) == (0, 1, 2))


# the missing edge, its formula in the two given arrows, and its name
CASES = [
    (1, r"f_{12} \circ f_{01}", {(0, 1): "a", (1, 2): "b"}, lambda a, b: mul(b, a)),
    (0, r"f_{02} \circ f_{01}^{-1}", {(0, 1): "a", (0, 2): "b"}, lambda a, b: mul(b, inv(a))),
    (2, r"f_{12}^{-1} \circ f_{02}", {(0, 2): "a", (1, 2): "b"}, lambda a, b: mul(inv(b), a)),
]
EDGES = [(0, 1), (1, 2), (0, 2)]
for k, _, given, f in CASES:
    miss = next(e for e in EDGES if e not in given)
    assert k not in miss and all(k in e for e in given)
    for a in G:
        for b in G:
            v = {e: (a if n == "a" else b) for e, n in given.items()}
            good = [x for x in G if mul({**v, miss: x}[(1, 2)], {**v, miss: x}[(0, 1)]) == {**v, miss: x}[(0, 2)]]
            assert good == [f(a, b)]

W, H = 5.2, 1.75
V = [np.array([0.0, 0.0]), np.array([0.55, 0.85]), np.array([1.1, 0.0])]
BASE = [np.array([0.3 + 1.75 * i, 0.55]) for i in range(3)]
POS = {(0, 1): "left", (1, 2): "right", (0, 2): "below"}
ALT = ("Three triangles with the vertices 0 at the left, 1 at the top and 2 at the right. For k = 1 the arrows from 0 to "
       "1 and from 1 to 2 are solid, and the arrow from 0 to 2 is dashed with the label f12 after f01. For k = 0 the "
       "arrow from 1 to 2 is dashed with the label f02 after the inverse of f01. For k = 2 the arrow from 0 to 1 is "
       "dashed with the label inverse of f12 after f02.")


@figure("f11-hlea-horn", size=(W, H), alt=ALT)
def horn(c):
    c.view(0, W, 0, H)
    for o, (k, form, given, _) in zip(BASE, CASES):
        c.label(o + (0.55, -0.42), rf"\Lambda^2_{k}", pos="center", size="footnotesize")
        for e in EDGES:
            p, q = o + V[e[0]], o + V[e[1]]
            d = (q - p) / np.linalg.norm(q - p)
            solid = e in given
            c.path([p + 0.07 * d, q - 0.07 * d], color="ink" if solid else "accent", width=0.9 if solid else 1.1,
                   dash="solid" if solid else "dashed", arrow="->")
            c.label((p + q) / 2, f"f_{{{e[0]}{e[1]}}}" if solid else form, pos=POS[e], size="scriptsize",
                    color="ink" if solid else "accent", gap=2.0 if e == (0, 2) else 4.0)
        for i, pos in ((0, "left"), (1, "above"), (2, "right")):
            c.point(o + V[i], str(i), pos=pos, size="scriptsize")
