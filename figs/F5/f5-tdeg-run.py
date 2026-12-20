"""F5, Chapter 11, fig:tdeg-run. The actions of FriedbergMuchnik against Opponents in 12 stages.

One row for each action: the stage, the requirement, the number that it puts into A or B, the use, and the
requirements that it injures. The program runs friedberg_muchnik, the mirror of FriedbergMuchnik in priority.go,
and checks the eight events of the text and the final sets.
"""

from f5kit import table
from f5tdeg import OPPONENTS, friedberg_muchnik

from mhb.figlib import FULL, figure, tint

A, B, EVENTS, _, ACTS, INJ, _ = friedberg_muchnik(OPPONENTS, 12)
assert EVENTS == [(3, 2, 3, 0, []), (4, 3, 4, 0, []), (5, 1, 2, 4, [2, 3]), (6, 0, 1, 3, [1]), (7, 2, 11, 0, []),
                  (8, 1, 10, 12, [2]), (9, 2, 21, 0, []), (10, 3, 27, 0, [])]
assert A == [1, 3, 11, 21] and B == [2, 4, 10, 27]
assert INJ[:4] == [0, 1, 2, 1] and ACTS[:4] == [1, 2, 3, 2]

ROWS = [[r"\text{stage}", r"\text{acts}", r"\text{puts in}", r"\text{use}", r"\text{injures}"]]
for s, i, x, u, injured in EVENTS:
    ROWS.append([str(s), f"R_{i}", f"{x} \\in {'A' if i % 2 == 0 else 'B'}", str(u),
                 ", ".join(f"R_{j}" for j in injured) if injured else "-"])

ALT = ("A table with eight rows. Stage 3: R_2 puts 3 into A, use 0. Stage 4: R_3 puts 4 into B, use 0. Stage 5: "
       "R_1 puts 2 into B, use 4, injures R_2 and R_3. Stage 6: R_0 puts 1 into A, use 3, injures R_1. Stage 7: "
       "R_2 puts 11 into A, use 0. Stage 8: R_1 puts 10 into B, use 12, injures R_2. Stage 9: R_2 puts 21 into A, "
       "use 0. Stage 10: R_3 puts 27 into B, use 0.")


@figure("f5-tdeg-run", size=(FULL * 0.75, 2.3), alt=ALT)
def run_fig(c):
    c.view(-0.1, 7.6, -4.6, 0.1)
    table(c, 0.0, 0.0, [1.2, 1.2, 1.9, 1.0, 2.1], 0.5, ROWS,
          shade=lambda i, j: tint("accent", 0.88) if i > 0 and ROWS[i][4] != "-" else None)
