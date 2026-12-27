"""F14, Chapter 9, fig:rphf-fusion-s3. The graph of products with the plane V of S_3, and the powers of V.

The program finds the graph from the character table, counts the walks from the vertex 1, and compares the numbers with
the multiplicities in the powers of V.
"""

from mhb.figlib import FULL, figure, style

SIZE, CHI = (1, 3, 2), ((1, 1, 1), (1, -1, 1), (2, 0, -1))              # the classes of 1, (12), (123)


def split(chi):
    out = [sum(s * x * y for s, x, y in zip(SIZE, chi, irr)) for irr in CHI]
    assert all(v % 6 == 0 for v in out)
    return tuple(v // 6 for v in out)


EDGES = [split([x * y for x, y in zip(irr, CHI[2])]) for irr in CHI]
assert EDGES == [(0, 0, 1), (0, 0, 1), (1, 1, 1)]
STEPS = 5
WALKS = [(1, 0, 0)]
for n in range(STEPS):
    WALKS.append(tuple(sum(WALKS[-1][i] * EDGES[i][j] for i in range(3)) for j in range(3)))
assert WALKS == [split([v ** n for v in CHI[2]]) for n in range(STEPS + 1)]
assert WALKS == [(1, 0, 0), (0, 0, 1), (1, 1, 1), (1, 1, 3), (3, 3, 5), (5, 5, 11)]

ALT = ("Left: a graph with three vertices. The vertex V is joined to the vertex 1 and to the vertex s by an edge, and it "
       "has a loop. Right: six columns for n = 0 to 5 with three numbers each, for 1, s and V: 1, 0, 0, then 0, 0, 1, "
       "then 1, 1, 1, then 1, 1, 3, then 3, 3, 5, then 5, 5, 11. Lines between neighbour columns join the rows as the "
       "edges of the graph do.")
Y = (2.6, 1.6, 0.6)                                    # the heights of the rows 1, s and V


@figure("f14-rphf-fusion-s3", size=(FULL, 2.2), alt=ALT)
def fusion(a):
    import numpy as np
    at = {"1": (0.5, 2.3), "s": (0.5, 0.9), "V": (2.1, 1.6)}
    for k in "1s":
        a.path([at[k], at["V"]], color="ink", width=style.CURVE)
    r = 0.36
    a.path([(2.1 + r + r * np.cos(t), 1.6 + r * np.sin(t)) for t in np.linspace(-np.pi, np.pi, 60)], color="ink",
           width=style.CURVE)
    for k, p in at.items():
        a.point(p, color="accent", r=2.7)
        a.label(p if k != "V" else (p[0] - 0.12, p[1] + 0.05), k, pos="left" if k != "V" else "above", size="small")

    x0, dx = 5.2, 1.45
    for j, k in enumerate("1sV"):
        a.label((x0 - 0.9, Y[j]), k, pos="center", size="small", color="accent")
    gap = 0.3
    for n in range(STEPS):
        for i in range(3):
            for j in range(3):
                if WALKS[n][i] and EDGES[i][j]:
                    p, q = np.array([x0 + n * dx, Y[i]]), np.array([x0 + (n + 1) * dx, Y[j]])
                    u = (q - p) / np.linalg.norm(q - p)
                    a.path([p + gap * u, q - gap * u], color="muted", width=style.CONSTR)
    for n, col in enumerate(WALKS):
        a.label((x0 + n * dx, -0.15), f"n = {n}", pos="center", size="footnotesize", color="muted")
        for j, v in enumerate(col):
            a.label((x0 + n * dx, Y[j]), str(v), pos="center", size="small", color="ink" if v else "muted")
