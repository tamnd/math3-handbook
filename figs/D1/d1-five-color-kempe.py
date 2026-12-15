"""D1, Chapter 13, fig:five-color-kempe. The Kempe chain step of the five color theorem.

A vertex v of degree 5 is not colored yet; its neighbours v1, ..., v5, in clockwise order, carry the colors 1 to 5.
(a) The vertices of colors 1 and 3 that can be reached from v1 through vertices of colors 1 and 3 form the Kempe
chain of v1, drawn with thick edges; it does not reach v3. (b) After the colors 1 and 3 are swapped on the chain,
no neighbour of v has color 1, and v takes it. (c) In another graph the chain of v1 reaches v3. With v it closes a
cycle, shaded, that has v2 inside and v4 outside, so the chain of colors 2 and 4 from v2 cannot reach v4. The method:
the program checks that each coloring is proper, finds the chains by breadth-first search, checks that the drawings
have no crossings, and tests on which side of the cycle v2 and v4 lie.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d1color import adjacency, crossings, proper, vertex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

RING = {f"v{k}": (math.cos(math.radians(90 - 72 * (k - 1))), math.sin(math.radians(90 - 72 * (k - 1))))
        for k in range(1, 6)}
BASE_E = [("v", f"v{k}") for k in range(1, 6)] + [(f"v{k}", f"v{k % 5 + 1}") for k in range(1, 6)]
BASE_C = {f"v{k}": k for k in range(1, 6)}

POS_A = {"v": (0.0, 0.0), **RING, "x": (0.55, 1.75), "y": (1.75, 1.05), "z": (0.0, -1.75), "w": (-1.75, -0.45)}
E_A = BASE_E + [("x", "v1"), ("x", "v2"), ("y", "x"), ("y", "v2"), ("z", "v3"), ("z", "v4"), ("w", "v4"),
                ("w", "v5")]
COL_A = {**BASE_C, "x": 3, "y": 1, "z": 1, "w": 2}

POS_C = {"v": (0.0, 0.0), **RING, "x": (1.15, 1.45), "y": (1.85, -0.25), "w": (-1.75, -0.45)}
E_C = BASE_E + [("x", "v1"), ("x", "v2"), ("y", "x"), ("y", "v2"), ("y", "v3"), ("w", "v4"), ("w", "v5")]
COL_C = {**BASE_C, "x": 3, "y": 1, "w": 2}


def chain(edges, col, start, pair):
    adj = adjacency({u for e in edges for u in e}, edges)
    seen, todo = {start}, [start]
    while todo:
        u = todo.pop()
        for w in adj[u]:
            if w not in seen and col.get(w) in pair:
                seen.add(w)
                todo.append(w)
    return seen


def colored(edges):
    return [e for e in edges if "v" not in e]


assert proper(colored(E_A), COL_A) and proper(colored(E_C), COL_C)
CH_A = chain(E_A, COL_A, "v1", (1, 3))
assert CH_A == {"v1", "x", "y"} and "v3" not in CH_A
COL_B = {u: (4 - c if u in CH_A and c in (1, 3) else c) for u, c in COL_A.items()}
assert proper(colored(E_A), COL_B) and 1 not in {COL_B[f"v{k}"] for k in range(1, 6)}
COL_B["v"] = 1
assert proper(E_A, COL_B)
CH_C = chain(E_C, COL_C, "v1", (1, 3))
assert "v3" in CH_C
CYCLE = ["v", "v1", "x", "y", "v3"]
assert all(b in adjacency(POS_C, E_C)[a] for a, b in zip(CYCLE, CYCLE[1:] + CYCLE[:1]))
assert chain(E_C, COL_C, "v2", (2, 4)) == {"v2"}
for pos, es in ((POS_A, E_A), (POS_C, E_C)):
    assert not crossings({e: [pos[e[0]], pos[e[1]]] for e in es})


def inside(p, poly):
    x, y = p
    n, odd = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            odd = not odd
    return odd


assert inside(POS_C["v2"], [POS_C[u] for u in CYCLE]) and not inside(POS_C["v4"], [POS_C[u] for u in CYCLE])

ALT = ("Three panels, each a vertex v in the middle joined to five neighbours v1 to v5 around it, colored 1 to 5 "
       "clockwise from the top, with a few more vertices outside. (a) v is blank; the vertices v1, x and y, colored "
       "1, 3, 1, are joined by thick edges: the chain of colors 1 and 3 from v1. It does not reach v3. (b) On that "
       "chain the colors 1 and 3 are swapped, so v1 has color 3 and v gets color 1. (c) In a second graph the chain "
       "v1, x, y reaches v3; the cycle through v, v1, x, y and v3 is shaded and holds v2 inside, while v4 lies "
       "outside.")

R = 0.21


def draw(c, pos, edges, col, thick=(), shade=None):
    if shade:
        c.region([pos[u] for u in shade], color="muted", k=0.8)
    for u, w in edges:
        on = u in thick and w in thick
        c.segment(pos[u], pos[w], width=2.0 if on else 0.7)
    for u, p in pos.items():
        vertex(c, p, col.get(u), r=R)
        if u in RING or u == "v":
            name = u if u == "v" else f"v_{u[1]}"
            ang = 90 - 72 * (int(u[1]) - 1) if u != "v" else -90
            c.label(p, name, pos=ang if u != "v" else "below", size="scriptsize", gap=8 if u != "v" else 7)
        else:
            c.label(p, u, pos="above", size="scriptsize", gap=7)


@figure("d1-five-color-kempe", size=(FULL, 2.0), panels=3, alt=ALT)
def kempe(a, b, c):
    draw(a, POS_A, E_A, COL_A, thick=CH_A)
    a.caption = r"the chain of $v_1$ in colors 1, 3"
    draw(b, POS_A, E_A, COL_B, thick=CH_A)
    b.caption = r"swap 1 and 3 on it; $v$ gets 1"
    draw(c, POS_C, E_C, COL_C, thick=CH_C, shade=CYCLE)
    c.caption = r"the chain reaches $v_3$ and fences $v_2$ in"
