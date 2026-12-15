"""D11, Chapter 1, fig:atk-handshake. The handshakes of the party of Mr and Mrs Smith and four other couples.

Each person is marked with the number of hands that person shook; Mr Smith is marked S. Partners sit side by side,
joined by a dashed line. The method: two people shook hands exactly when they are not partners and their numbers add
up to at least 9, where Mr Smith counts as 4. The program builds this graph, checks that it has no handshake between
partners, that the nine guests' numbers are 0 to 8, that Mr Smith shook 4 hands, and that the edges number 20.
"""

import math

from mhb.figlib import FULL, figure

COUPLES = [("8", "0"), ("7", "1"), ("6", "2"), ("5", "3"), ("4", "S")]
PEOPLE = [p for c in COUPLES for p in c]
VALUE = {p: (4 if p == "S" else int(p)) for p in PEOPLE}
PARTNER = {a: b for a, b in COUPLES} | {b: a for a, b in COUPLES}
EDGES = [(p, q) for i, p in enumerate(PEOPLE) for q in PEOPLE[i + 1:]
         if PARTNER[p] != q and VALUE[p] + VALUE[q] >= 9]
DEG = {p: sum(p in e for e in EDGES) for p in PEOPLE}
assert all(DEG[p] == VALUE[p] for p in PEOPLE)
assert sorted(DEG[p] for p in PEOPLE if p != "S") == list(range(9)) and DEG["S"] == 4
assert len(EDGES) == 20 and not any(PARTNER[p] == q for p, q in EDGES)

# The ten people sit evenly round a circle, partners side by side.
POS = {}
for i, p in enumerate(PEOPLE):
    t = math.radians(108 - 36 * i)
    POS[p] = (1.6 * math.cos(t), 1.6 * math.sin(t))

ALT = ("Ten dots round a circle in five pairs of partners joined by dashed lines: 8 and 0, 7 and 1, 6 and 2, 5 and "
       "3, and 4 with S. Solid lines show the handshakes: each dot has as many lines as its number. The dot 4, Mrs "
       "Smith, is in the accent colour.")


@figure("d11-atk-handshake", size=(FULL, 2.4), alt=ALT)
def handshake(c):
    for p, q in EDGES:
        c.segment(POS[p], POS[q], color="muted", width=0.5)
    for a, b in COUPLES:
        c.segment(POS[a], POS[b], color="ink", width=0.8, dash="dashed")
    for p in PEOPLE:
        x, y = POS[p]
        lab = r"\mathrm{S}" if p == "S" else p
        mrs = p == "4"
        c.point((x, y), r=2.4, color="accent" if mrs else "ink")
        c.label((x, y), lab, pos=math.degrees(math.atan2(y, x)), color="accent" if mrs else "ink")
