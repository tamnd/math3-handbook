"""C21, Chapter 4, fig:lmkh-end-of-line. The graph of an instance of END-OF-LINE with n = 4.

The circuits succ and pred are given here by their tables on the 16 strings of four bits. The program checks the
condition of def:lmkh-end-of-line, pred(0000) = 0000 != succ(0000), builds the graph with an edge x -> y when
succ(x) = y and pred(y) = x, and checks that each node has at most one edge in and one edge out. It finds the
solutions, the strings x with pred(succ(x)) != x or succ(pred(x)) != x != 0000, and checks that they are the ends
and the starts other than 0000 of the paths: the walk from 0000 ends at 1010, the path 0011 -> 1011 -> 1001 gives
two solutions, and the two cycles and the two single nodes give none.
"""

from mhb.figlib import FULL, figure

NODES = [format(i, "04b") for i in range(16)]
LINES = [["0000", "0100", "0110", "1110", "1010"], ["0011", "1011", "1001"]]
CYCLES = [["0101", "1101", "1100"], ["0010", "0111", "1111"]]
SINGLE = ["0001", "1000"]
SUCC = {x: x for x in NODES}
PRED = {x: x for x in NODES}
for line in LINES:
    for a, b in zip(line, line[1:]):
        SUCC[a], PRED[b] = b, a
for cyc in CYCLES:
    for a, b in zip(cyc, cyc[1:] + cyc[:1]):
        SUCC[a], PRED[b] = b, a
SRC = "0000"
assert sorted(sum(LINES, []) + sum(CYCLES, []) + SINGLE) == NODES
assert PRED[SRC] == SRC != SUCC[SRC]
EDGES = [(x, SUCC[x]) for x in NODES if SUCC[x] != x and PRED[SUCC[x]] == x]
assert all(sum(1 for a, _ in EDGES if a == x) <= 1 and sum(1 for _, b in EDGES if b == x) <= 1 for x in NODES)
SOL = {x for x in NODES if PRED[SUCC[x]] != x or (SUCC[PRED[x]] != x and x != SRC)}
WALK = [SRC]
while PRED[SUCC[WALK[-1]]] == WALK[-1]:
    WALK.append(SUCC[WALK[-1]])
assert WALK == LINES[0] and SOL == {"1010", "0011", "1001"}

POS = {}
for k, x in enumerate(LINES[0]):
    POS[x] = (1.3 * k, 2.4)
for k, x in enumerate(LINES[1]):
    POS[x] = (1.3 * k, 1.2)
POS["0001"], POS["1000"] = (3.9, 1.2), (5.2, 1.2)
for x0, cyc in ((0.0, CYCLES[0]), (2.6, CYCLES[1])):
    POS[cyc[0]], POS[cyc[1]], POS[cyc[2]] = (x0, -0.2), (x0 + 1.3, -0.2), (x0 + 0.65, 0.5)
BELOW = {CYCLES[0][0], CYCLES[0][1], CYCLES[1][0], CYCLES[1][1]}


def short(a, b, cut=0.17):
    (x0, y0), (x1, y1) = POS[a], POS[b]
    d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    return (x0 + cut * ux, y0 + cut * uy), (x1 - cut * ux, y1 - cut * uy)


ALT = ("Sixteen dots, each named by a string of four bits. Accent arrows lead from 0000 through 0100, 0110 and "
       "1110 to 1010. Below, ink arrows lead from 0011 through 1011 to 1001. Two triangles of arrows form the "
       "cycles 0101, 1101, 1100 and 0010, 0111, 1111, and the dots 0001 and 1000 have no arrows. The solutions "
       "1010, 0011 and 1001 are ringed.")


@figure("c21-lmkh-end-of-line", size=(FULL, 2.2), alt=ALT)
def end_of_line(p):
    p.view(-0.6, 5.8, -0.65, 2.85)
    for a, b in EDGES:
        on = a in WALK and b in WALK
        p.arrow(*short(a, b), color="accent" if on else "ink", width=1.1 if on else 0.8)
    for x in NODES:
        p.point(POS[x], r=1.6, color="accent" if x in WALK else "ink")
        if x in SOL:
            p.circle(POS[x], 0.1, color="ink", width=0.6)
        p.label(POS[x], x, pos="below" if x in BELOW else "above", gap=4.0, size="footnotesize", math=False)
