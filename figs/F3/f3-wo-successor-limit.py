"""F3, Chapter 3, fig:wo-successor-limit. The ordinals below omega times 2 + 3, with the limits marked.

The successor ordinals are small dots. The limit ordinals omega and omega times 2 are rings, each with a copy of omega
crowding toward it from the left and no point just before it. 0 is drawn as a square: it is neither. The program
checks which points are limits by the rule that a limit has no predecessor in the list.
"""

from mhb.figlib import FULL, figure

R, N = 0.7, 12
LEN = 4.0
PTS = [("0", 0.0)] + [(None, LEN * (1 - R ** k)) for k in range(1, N)]
PTS += [(r"\omega", LEN)] + [(None, LEN + LEN * (1 - R ** k)) for k in range(1, N)]
PTS += [(r"\omega \cdot 2", 2 * LEN)] + [(None, 2 * LEN + 0.55 * j) for j in range(1, 4)]
LIMITS = [r"\omega", r"\omega \cdot 2"]
assert [n for n, _ in PTS if n in LIMITS] == LIMITS
assert all(a[1] < b[1] for a, b in zip(PTS, PTS[1:]))

ALT = ("A line of dots from 0 up to omega times 2 plus 3. Small dots are successor ordinals. A copy of omega crowds "
       "toward a ring marked omega, then another copy crowds toward a ring marked omega times 2, which is followed by "
       "three more dots, marked omega times 2 plus 1, plus 2 and plus 3. The rings are the limit ordinals.")


@figure("f3-wo-successor-limit", size=(FULL, 0.95), alt=ALT)
def successor_limit(c):
    c.segment((0, 0), (2 * LEN + 1.9, 0), color="light")
    for name, x in PTS:
        if name in LIMITS:
            c.point((x, 0), r=2.4, hollow=True, color="accent")
            c.label((x, 0), name, pos="above", color="accent")
        elif name == "0":
            c.point((x, 0), r=1.8)
            c.label((x, 0), "0", pos="above")
        else:
            c.point((x, 0), r=1.2 if x % LEN > 0.4 * LEN or x > 2 * LEN else 1.5)
    c.label((PTS[1][1], 0), "1", pos="below", size="small")
    c.label((PTS[2][1], 0), "2", pos="below", size="small")
    c.label((PTS[N + 1][1], 0), r"\omega + 1", pos="below", size="small")
    c.label((2 * LEN + 1.65, 0), r"\omega \cdot 2 + 3", pos="below", size="small")
