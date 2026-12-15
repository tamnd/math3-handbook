"""D11, Chapter 1, fig:atk-backwards. The game to 100, solved from the end.

Two players take turns to add a whole number from 1 to 10 to a running total that starts at 0; the player who
reaches 100 wins. The marked totals 1, 12, 23, ..., 89, 100 are the ones to say. The method: the program finds the
totals from which the player to move loses, by working down from 100, and checks that the safe totals to say are
exactly those that leave 1 on division by 11.
"""

from mhb.figlib import FULL, figure

GOAL, TOP = 100, 10
# say[t] is True when the player who has just said t wins with best play.
say = {GOAL: True}
for t in range(GOAL - 1, -1, -1):
    say[t] = all(not say[t + k] for k in range(1, TOP + 1) if t + k <= GOAL)
SAFE = [t for t in range(1, GOAL + 1) if say[t]]
assert SAFE == list(range(1, GOAL + 1, 11)) and all(t % 11 == 1 for t in SAFE)

S = 0.05
ALT = ("A number line from 0 to 100 with a tick at every ten. Dots in the accent colour mark 1, 12, 23, 34, 45, 56, "
       "67, 78, 89 and 100. Arcs above the line join each marked number to the next one, and each arc carries the "
       "number 11.")


@figure("d11-atk-backwards", size=(FULL, 1.0), alt=ALT)
def backwards(c):
    c.number_line(0, GOAL * S, step=10 * S, labels=False, arrows="")
    for k in range(11):
        c.label((10 * k * S, 0), str(10 * k), pos="below", size="footnotesize", gap=3)
    for t in SAFE:
        c.point((t * S, 0), r=2.0, color="accent")
    for a, b in zip(SAFE, SAFE[1:]):
        m, r = (a + b) / 2 * S, (b - a) / 2 * S
        c.arc((m, 0.03), r, 15, 165, color="accent", width=0.6)
        c.label((m, 0.03 + r), "11", pos="above", size="footnotesize", color="accent", gap=1)
