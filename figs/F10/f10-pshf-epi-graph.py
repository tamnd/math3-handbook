"""F10, Chapter 1, fig:pshf-epi-graph. An epimorphism of graphs that has no section.

P is two separate edges u: 0 → 1 and v: 2 → 3. Q is the path x → y → z with the edges a and b. The map p sends u to a
and v to b, so it sends 0, 1, 2, 3 to x, y, y, z. It is onto at the vertices and at the edges, so it is an epi. A
section q: Q → P would send y to a vertex that is the target of q(a) = u and the source of q(b) = v, that is, to 1 and
to 2 at once. In fact Q has no map of graphs to P at all. The program checks that p is a map of graphs, that it is
onto at both stages, and that no map of graphs Q → P exists, by a search over all maps of vertices and edges.
"""

from itertools import product

from mhb.figlib import WIDE, figure

from _pshf import draw_graph

P_EDGES = [(0, 1), (2, 3)]
Q_EDGES = [(0, 1), (1, 2)]                 # x = 0, y = 1, z = 2
PV = [0, 1, 1, 2]                          # p at the vertices
PE = [0, 1]                                # p at the edges
assert all((PV[s], PV[t]) == Q_EDGES[PE[e]] for e, (s, t) in enumerate(P_EDGES))
assert set(PV) == {0, 1, 2} and set(PE) == {0, 1}


def graph_maps(src_n, src_e, dst_n, dst_e):
    out = []
    for fv in product(range(dst_n), repeat=src_n):
        for fe in product(range(len(dst_e)), repeat=len(src_e)):
            if all(dst_e[fe[k]] == (fv[s], fv[t]) for k, (s, t) in enumerate(src_e)):
                out.append((fv, fe))
    return out


sections = [(qv, qe) for qv, qe in graph_maps(3, Q_EDGES, 4, P_EDGES)
            if all(PV[qv[y]] == y for y in range(3)) and all(PE[qe[k]] == k for k in range(2))]
assert sections == [] and graph_maps(3, Q_EDGES, 4, P_EDGES) == []   # there is no map Q → P at all

ALT = ("Top: two separate edges, u from 0 to 1 and v from 2 to 3. Bottom: a path x to y to z with edges a and b. "
       "Dashed gray arrows go down from 0 to x, from 1 and 2 to y, and from 3 to z.")


@figure("f10-pshf-epi-graph", size=(WIDE, 1.7), alt=ALT)
def epi_graph(c):
    top = [(0.0, 1.0), (1.0, 1.0), (1.6, 1.0), (2.6, 1.0)]
    bot = [(0.0, 0.0), (1.3, 0.0), (2.6, 0.0)]
    draw_graph(c, top, P_EDGES, labels=["0", "1", "2", "3"], elabels=["u", "v"], lpos=["above"] * 4)
    draw_graph(c, bot, Q_EDGES, color="accent", labels=["x", "y", "z"], elabels=["a", "b"], lpos=["below"] * 3)
    for i, j in enumerate(PV):
        c.arrow((top[i][0], top[i][1] - 0.12), (bot[j][0], bot[j][1] + 0.12), color="muted", dash="dashed")
    c.text((-0.45, 1.0), "$P$", pos="left", size="footnotesize")
    c.text((-0.45, 0.0), "$Q$", pos="left", size="footnotesize")
    c.text((-0.25, 0.5), "$p$", pos="left", color="muted", size="footnotesize")
