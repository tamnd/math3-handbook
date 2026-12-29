"""D15, Chapter 3, fig:hash-cuckoo-graph. The cuckoo graph of ex:hash-cuckoo-insert: two tables of 5 cells, and the
keys A, ..., F with (h1, h2) = (0, 1), (0, 2), (1, 1), (1, 3), (0, 1), (1, 2). Each key is an edge from its cell in
the first table to its cell in the second table.

The program checks with union and find that the keys A, ..., E form one component with 5 vertices and 5 edges (one
cycle, made by the parallel edges A and E), and that with F the component has 6 edges on 5 vertices.
"""

from mhb.figlib import figure, style

R = 5
KEYS = {"A": (0, 1), "B": (0, 2), "C": (1, 1), "D": (1, 3), "E": (0, 1), "F": (1, 2)}


def components(names):
    parent = list(range(2 * R))

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for k in names:
        u, v = KEYS[k]
        a, b = find(u), find(R + v)
        if a != b:
            parent[a] = b
    out = {}
    for k in names:
        root = find(KEYS[k][0])
        out.setdefault(root, [set(), 0])
        out[root][0] |= {KEYS[k][0], R + KEYS[k][1]}
        out[root][1] += 1
    return [(len(vs), e) for vs, e in out.values()]


assert components("ABCDE") == [(5, 5)]
assert components("ABCDEF") == [(5, 6)]

ALT = ("Two columns of five dots, the cells 0 to 4 of the first table on the left and of the second table on the "
       "right, cell 0 at the top. Lines join the dots: A and E are two curved lines from left cell 0 to right cell "
       "1, B joins left 0 to right 2, C joins left 1 to right 1, D joins left 1 to right 3, and a dashed line F "
       "joins left 1 to right 2. Left cells 2, 3, 4 and right cells 0 and 4 are hollow and have no lines.")

X1, X2 = 0.0, 4.0
LABEL_AT = {"A": 0.5, "E": 0.5, "B": 0.72, "C": 0.25, "D": 0.72, "F": 0.45}


def y(i):
    return 4 - i


@figure("d15-hash-cuckoo-graph", size=(2.6, 2.0), aspect="equal", alt=ALT)
def draw(c):
    used1 = {u for u, _ in KEYS.values()}
    used2 = {v for _, v in KEYS.values()}
    for k, (u, v) in KEYS.items():
        p, q = (X1, y(u)), (X2, y(v))
        bend = {"A": 0.3, "E": -0.3}.get(k, 0.0)
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + bend)
        c.path([p, mid, q], color="ink", width=style.VECTOR, dash="dashed" if k == "F" else "solid", smooth=bend != 0)
        t = LABEL_AT[k]
        lp = mid if bend else (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        c.label(lp, rf"\mathrm{{{k}}}", pos="center", size="footnotesize", halo=True)
    for i in range(R):
        c.point((X1, y(i)), str(i), pos="left", hollow=i not in used1)
        c.point((X2, y(i)), str(i), pos="right", hollow=i not in used2)
    c.label((X1, 4.5), "T_1", pos="above", size="footnotesize", gap=1)
    c.label((X2, 4.5), "T_2", pos="above", size="footnotesize", gap=1)
