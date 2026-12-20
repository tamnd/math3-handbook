"""F5, Chapter 13, fig:mrdp-register. The numbers of prop:mrdp-register for the run of EvenNormal on the input 4.

trace runs EvenNormal (1 dec(1, 4), 2 dec(1, 2), 3 dec(2, 1)), the program of register.go, on 4; the run reaches
line 4 after s = 7 steps, so base_k gives K = 5 and B = 32, as Arithmetize does. The table has a column for each
step t and a row for each of R_1, Z_1, L_1, ..., L_4, M_1, X_1, with the digit of B^t in each cell. The program
checks the digits of R_1, the value R_1 = 1116260, and conditions (5), (6) and (7) of prop:mrdp-register digit by
digit for line 1, which holds dec(1, 4).
"""
from f5mrdp import EVEN_NORMAL, base_k, number, trace

from mhb.figlib import FULL, figure, tint

X = 4
RUN = trace(EVEN_NORMAL, X, 100)
N, S = len(EVEN_NORMAL), len(RUN) - 1
K = base_k(N, X, S)
B = 2 ** K
assert RUN[-1][0] == N + 1 and S == 7 and K == 5 and B == 32
R1 = [regs[1] for _, regs in RUN]
Z1 = [int(r > 0) for r in R1]
L = {i: [int(line == i) for line, _ in RUN] for i in range(1, N + 2)}
M1 = [int(line == 1 and r > 0) for (line, _), r in zip(RUN, R1)]
X1 = [l + z - 2 * m for l, z, m in zip(L[1], Z1, M1)]
assert R1 == [4, 3, 2, 2, 1, 0, 0, 0] and number(R1, B) == 1116260
assert all(sum(L[i][t] for i in L) == 1 for t in range(S + 1)) and L[N + 1] == [0] * S + [1]
assert all(x in (0, 1) for x in X1) and M1 == [1, 0, 0, 1, 0, 0, 0, 0] and X1 == [0, 1, 1, 0, 1, 0, 1, 0]
assert Z1 == [1] * 5 + [0] * 3
assert all((r + B // 2 - 1) >> (K - 1) & 1 == z for r, z in zip(R1, Z1))
TABLE = [("R_1", R1), ("Z_1", Z1)] + [(f"L_{i}", L[i]) for i in L] + [("M_1", M1), ("X_1", X1)]

ALT = ("A table with eight columns, t = 0 to 7, and nine rows. R_1: 4, 3, 2, 2, 1, 0, 0, 0. Z_1: 1 for the first "
       "five steps. L_1, L_2, L_3, L_4: a single 1 in each column, at the line of the step, L_4 only at t = 7. "
       "M_1: 1 at t = 0 and t = 3. X_1: 1 at t = 1, 2, 4 and 6. Right of R_1 its value 1116260 in base 32.")

W, H = 0.5, 0.36


@figure("f5-mrdp-register", size=(FULL, 2.3), alt=ALT)
def register(c):
    c.label((-0.1, H / 2), "t", pos="left", size="scriptsize")
    for t in range(S + 1):
        c.label(((t + 0.5) * W, H / 2), str(t), pos="center", size="scriptsize", color="muted")
    for r, (name, row) in enumerate(TABLE):
        y = -(r + 1) * H
        c.label((-0.1, y + H / 2), name, pos="left", size="scriptsize")
        for t, d in enumerate(row):
            fill = tint("accent", 0.7) if d else "white"
            c.path([(t * W, y), ((t + 1) * W, y), ((t + 1) * W, y + H), (t * W, y + H)], closed=True,
                   color="muted", width=0.3, fill=fill)
            c.label(((t + 0.5) * W, y + H / 2), str(d), pos="center", size="scriptsize")
    c.label(((S + 1) * W + 0.15, -H / 2), rf"R_1 = {number(R1, B)}", pos="right", size="scriptsize")
    c.label(((S + 1) * W + 0.15, -3 * H / 2), rf"B = 2^{K} = {B}", pos="right", size="scriptsize", color="muted")
