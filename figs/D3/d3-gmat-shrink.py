"""D3, Chapter 2, fig:gmat-shrink. Shrinking the blossom of fig:gmat-blossom, and lifting the path back.

Left: the graph G/B, where the blossom B = b c1 c2 c3 c4 is one vertex B. Right: G again. The method: the program
checks that r u B h g f is an augmenting path of M/B in G/B, and that the lifted path r u b c4 c3 c2 c1 h g f, which
enters B at c1 and goes round the even side to the base b, is an augmenting path of M in G.
"""

from mhb.figlib import FULL, figure, style

G = [("r", "u"), ("u", "b"), ("b", "c_1"), ("c_1", "c_2"), ("c_2", "c_3"), ("c_3", "c_4"), ("c_4", "b"),
     ("c_1", "h"), ("h", "g"), ("g", "f")]
M = {frozenset(e) for e in [("u", "b"), ("c_1", "c_2"), ("c_3", "c_4"), ("h", "g")]}
B = {"b", "c_1", "c_2", "c_3", "c_4"}
GB = sorted({frozenset("B" if x in B else x for x in e) for e in G if not set(e) <= B}, key=sorted)
MB = {frozenset("B" if x in B else x for x in e) for e in M if not set(e) <= B}
assert len(MB) == len(M) - 2


def augmenting(path, edges, mate):
    ok = all(frozenset(path[i:i + 2]) in edges for i in range(len(path) - 1))
    alt = all((frozenset(path[i:i + 2]) in mate) == (i % 2 == 1) for i in range(len(path) - 1))
    ends = not any(path[0] in e or path[-1] in e for e in mate)
    return ok and alt and ends and len(set(path)) == len(path)


SHORT = ["r", "u", "B", "h", "g", "f"]
LONG = ["r", "u", "b", "c_4", "c_3", "c_2", "c_1", "h", "g", "f"]
assert augmenting(SHORT, set(GB), MB) and augmenting(LONG, {frozenset(e) for e in G}, M)

POS = {"r": (-2.6, 0.0), "u": (-1.85, 0.0), "b": (-1.1, 0.0), "c_1": (-0.41, 0.95), "c_2": (0.71, 0.59),
       "c_3": (0.71, -0.59), "c_4": (-0.41, -0.95), "h": (0.35, 1.6), "g": (1.15, 1.6), "f": (1.95, 1.6)}
SPOS = {"r": (-2.6, 0.0), "u": (-1.85, 0.0), "B": (-0.6, 0.0), "h": (0.35, 1.6), "g": (1.15, 1.6),
        "f": (1.95, 1.6)}
SHIFT = 5.0

ALT = ("Two panels. Left: the path r, u, then one large vertex B, then h, g, f; the edges uB and hg are thick, and "
       "the whole path is drawn in color. Right: the original graph with the pentagon b, c1, c2, c3, c4. The colored "
       "path runs r, u, b, c4, c3, c2, c1, h, g, f, round the side of the pentagon away from the edge b c1.")


@figure("d3-gmat-shrink", size=(FULL, 1.9), alt=ALT)
def shrink(c):
    for e in GB:
        x, y = sorted(e)
        c.segment(SPOS[x], SPOS[y], color="series1", width=style.CURVE * 1.8 if e in MB else style.CURVE)
    for v, p in SPOS.items():
        c.point(p, v, pos="auto", r=6.0 if v == "B" else 2.4, hollow=v == "B")
    on = {frozenset(LONG[i:i + 2]) for i in range(len(LONG) - 1)}
    for x, y in G:
        p, q = (POS[x][0] + SHIFT, POS[x][1]), (POS[y][0] + SHIFT, POS[y][1])
        e = frozenset((x, y))
        c.segment(p, q, color="series1" if e in on else "muted",
                  width=style.CURVE * 1.8 if e in M else style.CURVE if e in on else style.VECTOR)
    for v, p in POS.items():
        c.point((p[0] + SHIFT, p[1]), v, pos="auto", r=2.4)
