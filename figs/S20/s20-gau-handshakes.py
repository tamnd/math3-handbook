"""S20, Chapter 3, fig:gau-handshakes (05-gau-backwards.md).

(a) Six points on a circle and all C(6, 2) = 15 segments between them: the handshakes of 6 people. The segments from
the first point (5 of them) are dark, and the others light. (b) The regular hexagon on the same points: its 6
sides in ink and its 6 * 3 / 2 = 9 diagonals dashed.
"""
import itertools
import math

from mhb.figlib import FULL, figure

n = 6
P = [(math.cos(math.pi / 2 + 2 * math.pi * i / n), math.sin(math.pi / 2 + 2 * math.pi * i / n)) for i in range(n)]
pairs = list(itertools.combinations(range(n), 2))
sides = [(i, j) for i, j in pairs if (j - i) % n in (1, n - 1)]
diags = [p for p in pairs if p not in sides]
assert len(pairs) == 15 == 5 + 4 + 3 + 2 + 1 and len(sides) == 6 and len(diags) == 9 == n * (n - 3) // 2


@figure("s20-gau-handshakes", size=(FULL * 0.9, 2.1), panels=2, alt="Left: six dots on a circle, joined by all 15 segments; the five segments from the top dot are dark. Right: a hexagon on the same six dots, with its six sides drawn solid and its nine diagonals dashed.")
def handshakes(a, b):
    a.circle((0, 0), 1, color="light", width=0.4)
    for i, j in pairs:
        a.segment(P[i], P[j], color="accent" if i == 0 else "muted", width=1.1 if i == 0 else 0.6)
    for p in P:
        a.point(p, color="ink", r=2.4)
    a.caption = "15 handshakes"
    for i, j in sides:
        b.segment(P[i], P[j], color="ink", width=1.1)
    for i, j in diags:
        b.segment(P[i], P[j], color="accent", width=0.7, dash="dashed")
    for p in P:
        b.point(p, color="ink", r=2.4)
    b.caption = "6 sides and 9 diagonals"
