"""D3, Chapter 9, fig:dig-de-bruijn. The de Bruijn graph B(2, 3) with an Euler circuit.

The vertices are 00, 01, 10, 11, and each word abc of length 3 is the arc from ab to bc. The method: the program runs
Hierholzer's algorithm as DeBruijn in examples/D3/digraph does (the arcs out of a vertex in the order of the added
letter, the start at 00), numbers the arcs in the order of the circuit, and checks that the last letters give the
sequence 0 1 0 1 1 1 0 0, in which each word of length 3 appears once around the end.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, loop  # noqa: E402

from mhb.figlib import figure  # noqa: E402

K, N = 2, 3
WORDS = ["00", "01", "10", "11"]
OUT = {w: [w[1:] + str(b) for b in range(K)] for w in WORDS}


def euler(out, start):
    nxt = {v: 0 for v in out}
    stack, circuit = [start], []
    while stack:
        v = stack[-1]
        if nxt[v] < len(out[v]):
            stack.append(out[v][nxt[v]])
            nxt[v] += 1
        else:
            circuit.append(stack.pop())
    return circuit[::-1]


C = euler(OUT, "00")
assert len(C) == K ** N + 1
STEPS = list(zip(C, C[1:]))
assert sorted(STEPS) == sorted((w, x) for w in WORDS for x in OUT[w])
SEQ = [x[-1] for x in C[1:]]
assert "".join(SEQ) == "01011100"
s = "".join(SEQ)
assert sorted((s + s)[i:i + N] for i in range(len(s))) == sorted(f"{i:03b}" for i in range(8))
NUM = {e: i + 1 for i, e in enumerate(STEPS)}
POS = {"00": (-1.3, 0.0), "01": (0.0, 0.85), "10": (0.0, -0.85), "11": (1.3, 0.0)}
BEND = {("01", "10"): 0.18, ("10", "01"): 0.18}
LOOP = {"00": 180.0, "11": 0.0}

ALT = ("Four dots labelled 00, 01, 10 and 11 in a diamond, 00 on the left and 11 on the right, with a loop at each "
       "of these two. Arrows go from 00 to 01, from 01 to 11, from 11 to 10, from 10 to 00, and both ways between 01 "
       "and 10. Each arrow and loop carries a number from 1 to 8.")


@figure("d3-dig-de-bruijn", size=(3.0, 2.0), alt=ALT)
def de_bruijn(c):
    for (u, v), k in NUM.items():
        if u == v:
            far = loop(c, POS[u], LOOP[u], r=0.2, gap=0.1)
            c.label(far, str(k), pos="left" if LOOP[u] == 180.0 else "right", size="small")
            continue
        b = BEND.get((u, v), 0.0)
        arc(c, POS[u], POS[v], gap=0.13, bend=b)
        p, q = POS[u], POS[v]
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = math.hypot(dx, dy)
        off = 0.13 + b * d / 2
        mid = ((p[0] + q[0]) / 2 - off * dy / d, (p[1] + q[1]) / 2 + off * dx / d)
        c.label(mid, str(k), pos="center", size="small")
    for w, p in POS.items():
        dot(c, p, label=w, pos={"00": "below", "01": "above", "10": "below", "11": "below"}[w])
