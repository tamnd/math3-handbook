"""D7, Chapter 9, fig:capm-regular. The graph on Z_7 with i adjacent to i + 1 and i + 2, and the extra edge 03. The program
goes through all edge sets that are regular of degree 3 and takes one with the fewest edges. Checked: the graph has 15 edges,
the average degree is 30/7, and the marked edges give the degrees 0 or 3."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

N = 7
EDGES = sorted({tuple(sorted((i, (i + d) % N))) for i in range(N) for d in (1, 2)} | {(0, 3)})
assert len(EDGES) == 15


def degrees(edges):
    d = [0] * N
    for a, b in edges:
        d[a] += 1
        d[b] += 1
    return d


assert sorted(degrees(EDGES)) == [4, 4, 4, 4, 4, 5, 5]
GOOD = []
for m in range(1, 1 << 15):
    if m.bit_count() % 3 == 0:
        s = [e for i, e in enumerate(EDGES) if m >> i & 1]
        if set(degrees(s)) <= {0, 3}:
            GOOD.append(s)
SUB = min(GOOD, key=lambda s: (len(s), s))
LEFT = [v for v in range(N) if degrees(SUB)[v] == 0]
print("regular edge sets:", len(GOOD), "chosen:", SUB, "without:", LEFT)

ALT = ("Seven points on a circle, named 0 to 6. Each is joined to the next two on both sides, and there is one more "
       "edge from 0 to 3. Six edges are thick. They join each two of the points 0, 1, 2 and 3, so each of these four "
       "points lies on exactly three thick edges. The points 4, 5 and 6 are hollow.")


@figure("d7-capm-regular", size=(FULL, 2.6), aspect="equal", alt=ALT)
def draw(c):
    at = [(1.2 * math.sin(2 * math.pi * i / N), 1.2 * math.cos(2 * math.pi * i / N)) for i in range(N)]
    for a, b in EDGES:
        if (a, b) not in SUB:
            c.segment(at[a], at[b], color="muted", width=style.CTRL)
    for a, b in SUB:
        c.segment(at[a], at[b], color="accent", width=2.0)
    for i, p in enumerate(at):
        c.point(p, r=2.6, hollow=i in LEFT)
        c.label((1.13 * p[0], 1.13 * p[1]), str(i), pos="center", size="footnotesize")
