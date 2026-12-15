"""D11, Chapter 7, fig:bij-cycle-lemma. The cycle lemma for the sequence 1, -1, 1, 1, -1, 1, 1 with sum k = 3.

The figure draws the partial sums S_0, S_1, ... of the sequence repeated around the circle, for two turns, so that
S_{j+7} = S_j + 3. A start s is good when all the partial sums from s are positive, that is, when S_j > S_s for all
j > s. These are the places where the walk is at a level for the last time. The method: the program computes the good
starts directly from the definition, checks that there are exactly k = 3 of them among the 7 starts, and that each is
the last place where the walk is at its level.
"""

from mhb.figlib import FULL, figure, tint

X = [1, -1, 1, 1, -1, 1, 1]
M, K = len(X), sum(X)
assert K == 3 and all(x <= 1 for x in X)
S = [0]
for j in range(3 * M):
    S.append(S[-1] + X[j % M])
GOOD = [s for s in range(M) if all(sum(X[(s + i) % M] for i in range(j)) > 0 for j in range(1, M + 1))]
assert len(GOOD) == K
LAST = [s for s in range(M) if all(S[j] > S[s] for j in range(s + 1, 3 * M + 1))]
assert LAST == GOOD

ALT = ("A walk on a grid that goes up or down one unit at each of 14 steps, the sequence 1, -1, 1, 1, -1, 1, 1 "
       "taken twice. Its height after one turn of 7 steps is 3. Three places in the first turn are marked in orange: "
       "the starts 2, 5 and 6, from which the walk never comes back down to the same height. A dashed line to the "
       "right of each marked place shows that the walk stays above it.")

SX, SY = 0.42, 0.42


@figure("d11-bij-cycle-lemma", size=(FULL, 2.2), alt=ALT)
def cycle(c):
    T = 2 * M
    for y in range(min(S[:T + 1]), max(S[:T + 1]) + 1):
        c.segment((0, y * SY), (T * SX, y * SY), color="light", width=0.3)
    c.segment((M * SX, -0.3), (M * SX, (max(S[:T + 1]) + 0.4) * SY), color=tint("ink", 0.5), width=0.5,
              dash="dashed")
    c.path([(j * SX, S[j] * SY) for j in range(T + 1)], color="ink", width=1.1)
    for j in range(T + 1):
        c.point((j * SX, S[j] * SY), r=1.3)
    for j in range(M):
        c.label(((j + 0.5) * SX, -0.45), "+1" if X[j] > 0 else "-1", pos="center", size="scriptsize", math=False)
    for g in GOOD:
        c.segment((g * SX, S[g] * SY), (T * SX, S[g] * SY), color="accent", width=0.8, dash="dashed")
        c.point((g * SX, S[g] * SY), r=2.4, color="accent")
        c.label((g * SX, S[g] * SY), f"s = {g}", pos="above left" if g == GOOD[-1] else "below", size="scriptsize")
    c.label((M * SX, (max(S[:T + 1]) + 0.4) * SY), r"\text{one turn: } S_7 = S_0 + 3", pos="above",
            size="scriptsize")
    c.label((T * SX + 0.15, S[T] * SY), r"S_{14} = 6", pos="right", size="scriptsize")
