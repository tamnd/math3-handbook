"""G5, Chapter 6, fig:shom-prism. The prisms Delta^1 x I and Delta^2 x I cut into simplices.

Left: the square with v_0, v_1 at the bottom and w_0, w_1 at the top, cut by the diagonal from v_0 to w_1 into
[v_0, w_0, w_1] and [v_0, v_1, w_1]. Right: three copies of the prism Delta^2 x I in a parallel projection, each with
one of the tetrahedra [v_0, w_0, w_1, w_2], [v_0, v_1, w_1, w_2], [v_0, v_1, v_2, w_2] drawn in ink and shaded. The
program checks in R^3 that the three tetrahedra have the volume 1/6 each, the volume of the prism 1/2 in all, that
they meet only in the inner faces [v_0, w_1, w_2] and [v_0, v_1, w_2], and the same for the two triangles of the square.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

B3 = {"v_0": (0, 0, 0), "v_1": (1, 0, 0), "v_2": (0, 1, 0), "w_0": (0, 0, 1), "w_1": (1, 0, 1), "w_2": (0, 1, 1)}
TETS = [("v_0", "w_0", "w_1", "w_2"), ("v_0", "v_1", "w_1", "w_2"), ("v_0", "v_1", "v_2", "w_2")]
vols = [abs(np.linalg.det(np.array([np.subtract(B3[t[k]], B3[t[0]]) for k in (1, 2, 3)]))) / 6 for t in TETS]
assert np.allclose(vols, [1 / 6] * 3) and abs(sum(vols) - 0.5) < 1e-12
shared = [set(s) & set(t) for s, t in itertools.combinations(TETS, 2)]
assert shared[0] == {"v_0", "w_1", "w_2"} and shared[2] == {"v_0", "v_1", "w_2"} and len(shared[1]) == 2
B2 = {"v_0": (0, 0), "v_1": (1, 0), "w_0": (0, 1), "w_1": (1, 1)}
TRIS = [("v_0", "w_0", "w_1"), ("v_0", "v_1", "w_1")]
assert set(TRIS[0]) & set(TRIS[1]) == {"v_0", "w_1"}


def proj(p):
    x, y, z = p
    return np.array([x + 0.42 * y, 0.32 * y + 1.0 * z])


ALT = ("On the left a square with corners v zero and v one at the bottom and w zero and w one at the top, cut by a "
       "diagonal from v zero to w one into two triangles. On the right three copies of a triangular prism, each with "
       "one tetrahedron shaded: v zero w zero w one w two, then v zero v one w one w two, then v zero v one v two w "
       "two.")

POS2 = {"v_0": "below left", "v_1": "below right", "w_0": "above left", "w_1": "above right"}
POS3 = {"v_0": "below left", "v_1": "below right", "v_2": "right", "w_0": "left", "w_1": "right", "w_2": "above"}
PRISM = [("v_0", "v_1"), ("v_1", "v_2"), ("v_0", "v_2"), ("w_0", "w_1"), ("w_1", "w_2"), ("w_0", "w_2"),
         ("v_0", "w_0"), ("v_1", "w_1"), ("v_2", "w_2")]


@figure("g5-shom-prism", size=(FULL * 0.9, 1.6), panels=2, ratios=(0.8, 3.0), alt=ALT)
def plot(a, b):
    P = {k: np.array(v, float) for k, v in B2.items()}
    a.region([P[k] for k in TRIS[0]], color="accent", k=0.6)
    a.region([P[k] for k in TRIS[1]], color="accent", k=0.85)
    a.polygon([P["v_0"], P["v_1"], P["w_1"], P["w_0"]], width=0.8)
    a.segment(P["v_0"], P["w_1"], width=0.8)
    for k, p in P.items():
        a.point(p, k, pos=POS2[k], r=1.6, size="scriptsize")
    a.view(-0.35, 1.35, -0.3, 1.3)

    for n, t in enumerate(TETS):
        off = np.array([1.85 * n, 0.0])
        Q = {k: proj(v) + off for k, v in B3.items()}
        for p, q in PRISM:
            b.segment(Q[p], Q[q], color="muted", width=0.5, dash="dashed" if "v_2" in (p, q) else "solid")
        for f in itertools.combinations(t, 3):
            b.region([Q[k] for k in f], color="accent", k=0.8)
        for p, q in itertools.combinations(t, 2):
            b.segment(Q[p], Q[q], color="ink", width=0.8)
        for k in t:
            b.point(Q[k], k, pos=POS3[k], r=1.5, size="scriptsize")
    b.view(-0.35, 5.15, -0.3, 1.55)
