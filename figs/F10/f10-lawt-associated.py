"""F10, Chapter 8, fig:lawt-associated. The associated sheaf of a graph for the operator not not, in three steps.

The graph G has the vertices u, v and the edges u -> v, u -> v and v -> v. The program first computes the closure of
the diagonal of G for not not: a pair of vertices lies in it when the two are equal, and a pair of edges when its value
goes to the top under not not. It takes the quotient I of G by this relation, and then the sheaf a G: as in Section 8.5
for presheaves, the edges of a G are the matching families for the covering sieve {s, t} on E, that is, the pairs of
vertices of I. It checks that I is separated (an edge of I is fixed by its two ends) and the sizes (vertices, edges)
of G, I and a G: (2, 3), (2, 2) and (2, 4).
"""

from mhb.figlib import FULL, figure

from _lawt import NAME, compose, graph_neg, graph_operators
from _pshf import draw_graph

NOTNOT = compose(graph_neg(), graph_neg())
assert NOTNOT in graph_operators()

GV = [0, 1]
GE = [(0, 1), (0, 1), (1, 1)]


def diag_value(i, k):
    """The value at E of the pair (i, k) of edges for the diagonal of G."""
    S = set()
    if i == k:
        S.add("1")
    if GE[i][0] == GE[k][0]:
        S.add("s")
    if GE[i][1] == GE[k][1]:
        S.add("t")
    return NAME[frozenset(S)]


assert all(NOTNOT[0][int(x == y)] == int(x == y) for x in GV for y in GV)     # at V the closed diagonal is equality
REL = {(i, k) for i in range(len(GE)) for k in range(len(GE)) if NOTNOT[1][diag_value(i, k)] == "1"}
CLASSES = []
for i in range(len(GE)):
    for cls in CLASSES:
        if (i, cls[0]) in REL:
            cls.append(i)
            break
    else:
        CLASSES.append([i])
IV = GV
IE = [GE[cls[0]] for cls in CLASSES]
assert len(set(IE)) == len(IE)                                                # I is separated
AV = IV
AE = [(x, y) for x in IV for y in IV]                                         # the matching families on {s, t}
assert set(IE) <= set(AE)
SIZES = [(len(GV), len(GE)), (len(IV), len(IE)), (len(AV), len(AE))]
assert SIZES == [(2, 3), (2, 2), (2, 4)]

ALT = ("Three graphs side by side on the two vertices u and v. Left, G: two parallel edges from u to v and a loop at "
       "v. Middle, I: one edge from u to v and the loop at v. Right, a G: an edge each way between u and v and a loop "
       "at each vertex.")

POS = [(0.0, 0.0), (1.0, 0.0)]
LAB = ["u", "v"]


def panel(c, edges, bends, loops, name, size):
    c.view(-0.45, 1.45, -0.5, 0.6)
    draw_graph(c, POS, edges, bends=bends, loops=loops, labels=LAB, lpos=["below", "below"])
    c.caption = f"${name}$, size ${size}$"


@figure("f10-lawt-associated", size=(FULL * 0.9, 1.3), panels=3, alt=ALT)
def associated(a, b, c):
    panel(a, GE, [0.22, -0.22, 0.0], [None, None, 90], "G", SIZES[0])
    panel(b, IE, [0.0, 0.0], [None, 90], "I", SIZES[1])
    loops = [90 if x == y else None for x, y in AE]
    bends = [0.0 if x == y else 0.22 for x, y in AE]
    panel(c, AE, bends, loops, "\\mathbf{a} G", SIZES[2])
