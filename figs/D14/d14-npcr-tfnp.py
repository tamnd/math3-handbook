"""D14, Chapter 2, fig:npcr-tfnp. A graph on the 16 words of length 4 with at most two neighbors for each vertex.

The program computes the degrees and walks from the known end to the other end.
"""

import itertools

from mhb.figlib import FULL, figure

PATHS = [["0000", "0110", "1011", "0101", "1000", "0011", "1101"], ["0100", "1110", "1001", "0010"]]
CYCLE = ["0001", "1010", "0111", "1111", "1100"]
EDGES = [e for p in PATHS for e in itertools.pairwise(p)] + list(itertools.pairwise([*CYCLE, CYCLE[0]]))
WORDS = ["".join(w) for w in itertools.product("01", repeat=4)]
NBR = {w: [b if a == w else a for a, b in EDGES if w in (a, b)] for w in WORDS}
assert sorted(PATHS[0] + PATHS[1] + CYCLE) == WORDS and max(len(v) for v in NBR.values()) == 2
ODD = [w for w in WORDS if len(NBR[w]) % 2]
assert ODD == ["0000", "0010", "0100", "1101"]


def walk(w):
    seen = [w]
    while nxt := [v for v in NBR[seen[-1]] if v not in seen]:
        seen.append(nxt[0])
    return seen


assert walk("0000") == PATHS[0] and walk("0000")[-1] == "1101"

ALT = ("Sixteen dots with words of four letters. The upper row is a path of seven dots from 0000, an empty dot with the "
       "word known, to 1101: 0000, 0110, 1011, 0101, 1000, 0011, 1101. Below on the left is a path of four dots: 0100, "
       "1110, 1001, 0010. Below on the right is a cycle of five dots: 0001, 1010, 0111, 1111, 1100. The ends 1101, "
       "0100 and 0010 have rings and are the solutions.")


def places():
    at = {w: (1.5 * k, 0.35 * (k % 2)) for k, w in enumerate(PATHS[0])}
    at |= {w: (1.5 * k, -1.9 + 0.35 * (k % 2)) for k, w in enumerate(PATHS[1])}
    at |= dict(zip(CYCLE, [(6.1, -1.9), (6.9, -1.2), (8.2, -1.2), (9.0, -1.9), (7.55, -2.4)]))
    return at


@figure("d14-npcr-tfnp", size=(FULL, 2.0), alt=ALT)
def tfnp(c):
    at = places()
    for a, b in EDGES:
        c.segment(at[a], at[b], color="accent" if a in PATHS[0] else "ink", width=1.1)
    for w, p in at.items():
        if w in ODD and w != "0000":
            c.point(p, color="accent", hollow=True, r=4.2)
        c.point(p, color="ink", hollow=w == "0000", r=2.4 if w == "0000" else 1.9)
        below = w in ("0001", "1111", "1100") or (w in PATHS[0] + PATHS[1] and p[1] in (0, -1.9))
        c.label(p, rf"\mathtt{{{w}}}", pos="below" if below else "above", size="footnotesize", gap=5)
    c.text((-0.25, 0), "known", pos="left", size="footnotesize")
    c.text((9.25, 0), "solution", pos="right", size="footnotesize")
