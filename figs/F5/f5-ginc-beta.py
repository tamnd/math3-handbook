"""F5, Chapter 9, fig:ginc-beta. The run of the addition program on (2, 1) as one sequence with a beta code.

The program traces ADD (the program Add of examples/F5/regm) on (2, 1): 12 configurations, 11 steps, registers 0 to
3, so 5 entries each and 60 in all. It finds c and d by alg:inc-beta as FindBeta does and checks the numbers of the
test TestAddExample: d = 59! and c of 4891 digits. Configuration c_s starts at the place 5s.
"""

import math

from f5ginc import digits, find_beta, sequence
from f5kit import ADD, max_reg, table, trace

from mhb.figlib import FULL, figure, tint

TR = trace(ADD, 2, 1)
B = max_reg(ADD) + 2
SEQ = sequence(ADD, 2, 1)
C, D = find_beta(SEQ)
assert len(TR) == 12 and B == 5 and len(SEQ) == 60
assert D == math.factorial(59) and digits(C) == 4891
assert all(SEQ[B * s:B * s + B] == [l, *regs] for s, (l, regs) in enumerate(TR))
assert TR[-1] == (7, (3, 0, 0, 0))

ALT = ("A table with 12 columns c_0 to c_11 and 5 rows: the label l and the registers R_0 to R_3. The column c_0 "
       "holds 1, 0, 2, 1, 0 and the last column c_11 holds 7, 3, 0, 0, 0, which halts with 3 in R_0. Under the "
       "columns stand the places 0, 5, 10, up to 55 where each configuration starts. A line below says that the 60 "
       "entries are beta(c, d, i) for d = 59! and a number c with 4891 digits.")


@figure("f5-ginc-beta", size=(FULL, 1.85), alt=ALT)
def beta(c):
    c.view(-0.2, 9.3, -2.85, 0.45)
    rows = [[""] + [f"c_{{{s}}}" for s in range(len(TR))]]
    names = [r"\ell"] + [f"R_{r}" for r in range(B - 1)]
    for k in range(B):
        rows.append([names[k]] + [str(SEQ[B * s + k]) for s in range(len(TR))])
    last = len(TR)
    table(c, 0.0, 0.3, [0.8] + [0.7] * len(TR), 0.38, rows, size="scriptsize",
          shade=lambda i, j: tint("accent", 0.85) if j == last and i > 0 else None)
    for s in range(len(TR)):
        c.label((0.8 + 0.7 * s + 0.35, -2.2), str(B * s), pos="center", size="tiny", color="muted")
    c.label((0.75, -2.2), r"\text{place}", pos="left", size="tiny", color="muted")
    c.label((4.95, -2.6), r"60 \text{ entries } \beta(c, d, i), \quad d = 59!, \quad c \text{ of } 4891 \text{ digits}",
            pos="center", size="scriptsize")
