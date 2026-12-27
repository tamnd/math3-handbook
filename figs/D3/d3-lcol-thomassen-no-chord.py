"""D3, Chapter 7, fig:lcol-thomassen-no-chord. The second case of the proof of Thomassen's theorem: no chord, and the
last vertex v_k of the outer cycle is removed with two colors kept in reserve.

The outer cycle is v1, ..., v6 with v6 = v_k and v5 = v_{k-1}. The neighbours of v_k are v1, u1, u2, u3, v5 in this
order, and z is a further inner vertex. The method: the program checks that the graph is a near-triangulation without
a chord, that the neighbours of v_k form the path v1 u1 u2 u3 v5, and that G - v_k is a near-triangulation with the
outer cycle v1 v2 v3 v4 v5 u3 u2 u1.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, ring  # noqa: E402
from lcolkit import chords, dot, near_triangulation  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

OUTER = ["v1", "v2", "v3", "v4", "v5", "vk"]
POS = dict(zip(OUTER, ring(6, 1.2, start=240.0))) | {"u1": (-0.52, -0.55), "u2": (-0.3, 0.0), "u3": (-0.52, 0.55),
                                                      "z": (0.45, 0.0)}
FAN = ["v1", "u1", "u2", "u3", "v5"]
FACES = [("vk", FAN[i], FAN[i + 1]) for i in range(4)]
REST = ["v1", "v2", "v3", "v4", "v5", "u3", "u2", "u1"]
FACES += [("z", REST[i], REST[(i + 1) % 8]) for i in range(8)]
EDGES = near_triangulation(OUTER, FACES)
assert chords(OUTER, EDGES) == []
NB = sorted({w for e in EDGES if "vk" in e for w in e if w != "vk"})
assert NB == sorted(FAN) and all(tuple(sorted((FAN[i], FAN[i + 1]))) in EDGES for i in range(4))
INNER = near_triangulation(REST, FACES[4:])
assert chords(REST, INNER) == []
NAME = {"v1": "v_1", "v2": "v_2", "v3": "v_3", "v4": "v_4", "v5": "v_{k-1}", "vk": "v_k", "u1": "u_1",
        "u2": "u_2", "u3": "u_3", "z": "z"}
LPOS = {"v1": "below left", "v2": "below right", "v3": "right", "v4": "above right", "v5": "above left",
        "vk": "left", "u1": "left", "u2": "above right", "u3": "left", "z": "above right"}

ALT = ("Two panels with a near-triangulation inside a hexagon v1, v2, v3, v4, v(k-1), v(k), with v(k) at the left. "
       "(a) The outer cycle is thick; v(k) is joined to v1 and v(k-1) on it, and by three dashed edges to the inner "
       "dots u1, u2, u3; one more dot z lies further inside. (b) v(k) and its edges are grey, and the new outer "
       "cycle v1, v2, v3, v4, v(k-1), u3, u2, u1 is thick; the dots u1, u2, u3 are now on the outer cycle.")


def ring_edges(cyc):
    return {frozenset((cyc[i], cyc[(i + 1) % len(cyc)])) for i in range(len(cyc))}


@figure("d3-lcol-thomassen-no-chord", size=(WIDE, 2.25), panels=2, alt=ALT)
def nochord(a, b):
    for e in EDGES:
        p, q = POS[e[0]], POS[e[1]]
        if frozenset(e) in ring_edges(OUTER):
            edge(a, p, q, width=style.VECTOR * 2.0)
        elif "vk" in e:
            edge(a, p, q, width=style.VECTOR * 1.4, dash="dashed")
        else:
            edge(a, p, q, color="muted")
        if "vk" in e:
            edge(b, p, q, color="light")
        elif frozenset(e) in ring_edges(REST):
            edge(b, p, q, width=style.VECTOR * 2.0)
        else:
            edge(b, p, q, color="muted")
    for v, p in POS.items():
        dot(a, p, 1 if v == "v1" else 2 if v == "v2" else None, NAME[v], pos=LPOS[v])
        if v == "vk":
            dot(b, p, hollow=True, r=2.0)
        else:
            dot(b, p, 1 if v == "v1" else 2 if v == "v2" else None, NAME[v], pos=LPOS[v])
    a.caption = r"$v_k$ and its neighbours"
    b.caption = r"$G - v_k$ and its outer cycle"
