"""D12, Chapter 12, fig:ckl-hamiltonian. The directed graph of the reduction for the single clause (x1 or not x2 or x3).

The graph is built as ToHamiltonian in examples/D12/sat/reduce.go builds it, for m = 1: each row has 3m + 3 = 6 nodes,
and the clause owns the nodes 2 and 3 of each row. The program lists all directed Hamiltonian cycles by a search. It
checks that the directions of the rows in the cycles give exactly the seven satisfying assignments, and draws the
cycle for x1 = 1, x2 = 0, x3 = 1 with the detour through c1 from the row of x1.
"""

from itertools import product

from mhb.figlib import FULL, figure, style, tint

CLAUSE = [(1, 1), (2, -1), (3, 1)]
N, L = 3, 6
ARCS = set()
for i in range(N):
    for k in range(L - 1):
        ARCS |= {((i, k), (i, k + 1)), ((i, k + 1), (i, k))}
    for e in ((i, 0), (i, L - 1)):
        if i == 0:
            ARCS.add(("s", e))
        if i + 1 < N:
            ARCS |= {(e, (i + 1, 0)), (e, (i + 1, L - 1))}
        else:
            ARCS.add((e, "t"))
ARCS.add(("t", "s"))
for var, sign in CLAUSE:
    a, b = (var - 1, 2), (var - 1, 3)
    if sign < 0:
        a, b = b, a
    ARCS |= {(a, "c"), ("c", b)}
NODES = sorted({u for u, _ in ARCS} | {v for _, v in ARCS}, key=str)
OUT = {u: [v for (x, v) in ARCS if x == u] for u in NODES}


def cycles():
    path, used = ["s"], {"s"}

    def go(u):
        for v in OUT[u]:
            if v == "s" and len(path) == len(NODES):
                yield list(path)
            elif v not in used:
                used.add(v)
                path.append(v)
                yield from go(v)
                path.pop()
                used.discard(v)
    yield from go("s")


def assignment(cyc):
    x = []
    for i in range(N):
        order = [k for (r, k) in (v for v in cyc if isinstance(v, tuple)) if r == i]
        x.append(1 if order[0] == 0 else 0)
    return tuple(x)


ALL = list(cycles())
SATS = {x for x in product([0, 1], repeat=3) if any((x[v - 1] == 1) == (s > 0) for v, s in CLAUSE)}
assert {assignment(cy) for cy in ALL} == SATS and len(SATS) == 7
SHOWN = next(cy for cy in ALL if assignment(cy) == (1, 0, 1) and cy[cy.index("c") - 1] == (0, 2))
HOT = set(zip(SHOWN, SHOWN[1:] + SHOWN[:1]))

DX, DY = 0.5, 0.85


def P(v):
    if v == "s":
        return (1.25, DY)
    if v == "t":
        return (1.25, -N * DY)
    if v == "c":
        return (3.6, -1.0 * DY)
    i, k = v
    return (k * DX, -i * DY)


ALT = ("Three rows of six nodes, for x1, x2 and x3, with arcs both ways between neighbours. A start node s above the "
       "first row has arcs to both its ends; the ends of each row have arcs to both ends of the next row, and the "
       "ends of the last row to an end node t below; a dashed arc goes from t back to s. A clause node c1 on the "
       "right is joined to the third and the fourth node of each row. A Hamiltonian cycle is drawn in the accent "
       "colour: it goes right in the rows of x1 and x3 and left in the row of x2, and in the row of x1 it makes the "
       "detour from the third node to c1 and back to the fourth node.")


@figure("d12-ckl-hamiltonian", size=(FULL * 0.95, 3.0), alt=ALT)
def hamiltonian(c):
    done = set()
    for u, v in sorted(ARCS, key=str):
        if (v, u) in done:
            continue
        done.add((u, v))
        hot = (u, v) in HOT or (v, u) in HOT
        tip = (u, v) if (u, v) in HOT else (v, u) if (v, u) in HOT else (u, v)
        p, q = P(tip[0]), P(tip[1])
        color, width = ("accent", style.CURVE) if hot else ("muted", style.CTRL)
        both = (v, u) in ARCS and not hot
        if "c" in (u, v):
            row = tip[0] if tip[1] == "c" else tip[1]
            bend = (P(row)[0] + 0.3, P(row)[1] + 0.32)
            pts = [p, bend, q] if tip[1] == "c" else [p, bend, q]
            c.path(pts, color=color, width=width, smooth=True, arrow="->")
        elif tip == ("t", "s"):
            c.path([p, (-0.6, -N * DY), (-0.6, DY), q], color=color, width=width, smooth=True, arrow="->",
                   dash="dashed")
        else:
            gap = 0.11
            d = ((q[0] - p[0]), (q[1] - p[1]))
            n = (d[0] ** 2 + d[1] ** 2) ** 0.5
            a = (p[0] + d[0] / n * gap, p[1] + d[1] / n * gap)
            b = (q[0] - d[0] / n * gap, q[1] - d[1] / n * gap)
            c.path([a, b], color=color, width=width, arrow="<->" if both else "->")
    for v in NODES:
        hot = v == "c"
        r = 0.16 if v in ("s", "t", "c") else 0.07
        c.circle(P(v), r, color="accent" if hot else "ink", width=style.CTRL,
                 fill=tint("accent", 0.75) if hot else "white")
    for v, name in (("s", "s"), ("t", "t"), ("c", "c_1")):
        c.label(P(v), name, pos="center", size="scriptsize")
    for i in range(N):
        c.label((-0.25, -i * DY), f"x_{i + 1}", pos="left", size="footnotesize")
