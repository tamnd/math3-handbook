"""D13, Chapter 2, fig:lnx-ladder. The steps of the proof of thm:lnx-width-two for the poset of ex:lnx-ladder: chains
a_1 < a_2 < a_3 and b_1 < b_2 < b_3 with b_2 < a_2. The numbers q_i = Pr(N >= i), where N counts the elements of the
chain b before a_1, are marked on a bar from 0 to 1, with the band from 1/3 to 2/3 shaded. Checked: e = 10, the law of
N is 3, 3, 3, 1 out of 10, the steps do not grow, and q_2 = 2/5 is the first q_i at most 2/3."""

from fractions import Fraction as Fr
from itertools import permutations

from mhb.figlib import figure, tint

NAMES = ["a1", "a2", "a3", "b1", "b2", "b3"]
REL = {("a1", "a2"), ("a2", "a3"), ("b1", "b2"), ("b2", "b3"), ("b2", "a2")}


def closed(rel):
    rel = set(rel)
    while True:
        new = {(x, w) for x, y in rel for z, w in rel if y == z} - rel
        if not new:
            return rel
        rel |= new


LESS = closed(REL)
EXT = [p for p in permutations(NAMES) if all(p.index(x) < p.index(y) for x, y in LESS)]
assert len(EXT) == 10
LAW = [0, 0, 0, 0]
for p in EXT:
    LAW[sum(1 for b in ("b1", "b2", "b3") if p.index(b) < p.index("a1"))] += 1
assert LAW == [3, 3, 3, 1] and all(LAW[i + 1] <= LAW[i] for i in range(3))
Q = [Fr(sum(LAW[i:]), 10) for i in range(5)]
assert Q == [1, Fr(7, 10), Fr(2, 5), Fr(1, 10), 0]
FIRST = next(i for i in range(5) if Q[i] <= Fr(2, 3))
assert FIRST == 2 and Fr(1, 3) < Q[FIRST]

ALT = ("A horizontal bar from 0 to 1 with a shaded band from 1/3 to 2/3. Five dots on it, labelled q_0 = 1, "
       "q_1 = 7/10, q_2 = 2/5, q_3 = 1/10 and q_4 = 0. Arcs above the bar join each dot to the next one on its left, "
       "with the step sizes 3/10, 3/10, 3/10 and 1/10. The dot q_2 lies in the band and is drawn in color.")


@figure("d13-lnx-ladder", size=(4.2, 1.2), aspect="equal", alt=ALT)
def ladder(c):
    L = 8.0
    c.rounded_rect(L / 3, -0.18, 2 * L / 3, 0.18, 0.02, color="light", width=0.3, fill=tint("accent", 0.8))
    c.segment((0, 0), (L, 0), color="ink", width=0.8)
    for t, s in ((0, "0"), (Fr(1, 3), "1/3"), (Fr(2, 3), "2/3"), (1, "1")):
        c.tick((float(t) * L, 0), (0, 1), length=4.0)
        c.label((float(t) * L, -0.15), s, pos="below", size="scriptsize")
    for i, q in enumerate(Q):
        x = float(q) * L
        col = "accent" if i == FIRST else "ink"
        c.point((x, 0), r=2.6, color=col)
        c.label((x, 0.15), f"q_{i}", pos="above", size="scriptsize", color=col)
    for i in range(4):
        x0, x1 = float(Q[i]) * L, float(Q[i + 1]) * L
        mid = (x0 + x1) / 2
        c.curve([(x0, 0.55), (mid, 0.95), (x1, 0.55)], color="muted", width=0.6, smooth=True)
        c.label((mid, 0.95), str(Fr(LAW[i], 10)), pos="above", size="scriptsize", color="muted")
