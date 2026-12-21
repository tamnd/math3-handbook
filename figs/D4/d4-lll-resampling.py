"""D4, Chapter 5, fig:lll-resampling. The steps of the resampling algorithm on a small formula of 3-SAT.

The formula has the variables x_1, ..., x_5 and the clauses C_1 = x_1 or x_2 or not x_3, C_2 = not x_2 or x_3 or x_4,
C_3 = x_3 or not x_4 or x_5 and C_4 = not x_1 or not x_3 or not x_5. The method: alg:lll-ksat with the generator
random.Random(1) draws each x_j as 0 or 1 with probability 1/2. While a clause is violated, it draws new values of
the 3 variables of the first violated clause. Each row of the table is one assignment, with the first violated
clause at the right; the boxes mark the variables that were drawn again. The program checks that the run has the 4
resamplings of C_1, C_4, C_2 and C_1, and that the last assignment 0, 1, 1, 1, 1 satisfies all clauses.
"""

import random

from mhb.figlib import WIDE, figure, style

CL = [[(0, False), (1, False), (2, True)], [(1, True), (2, False), (3, False)], [(2, False), (3, True), (4, False)],
      [(0, True), (2, True), (4, True)]]


def violated(c, x):
    return all((x[v] == 1) == neg for v, neg in c)


def run(rng):
    x = [rng.randrange(2) for _ in range(5)]
    rows, bads = [list(x)], []
    while True:
        b = next((i for i, c in enumerate(CL) if violated(c, x)), None)
        if b is None:
            return rows, bads
        for v, _ in CL[b]:
            x[v] = rng.randrange(2)
        bads.append(b)
        rows.append(list(x))


ROWS, BADS = run(random.Random(1))
assert BADS == [0, 3, 1, 0]
assert ROWS[-1] == [0, 1, 1, 1, 1] and not any(violated(c, ROWS[-1]) for c in CL)
DY = 0.6

ALT = ("A table with five rows, the steps 0 to 4. Each row lists the values 0 or 1 of x_1 to x_5 and, at the right, "
       "the first violated clause: C_1, C_4, C_2, C_1, and nothing in the last row. In each row after the first, a "
       "box marks the three values that were drawn again for the clause of the row above.")


@figure("d4-lll-resampling", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def resampling(c):
    c.label((0, DY), "t", pos="center", size="footnotesize")
    for j in range(5):
        c.label((1.2 + j, DY), f"x_{{{j + 1}}}", pos="center", size="footnotesize")
    c.segment((-0.4, DY / 2), (7.4, DY / 2), color="muted", width=style.CTRL)
    for t, row in enumerate(ROWS):
        y = -DY * t
        c.label((0, y), str(t), pos="center", size="footnotesize")
        for j, v in enumerate(row):
            c.label((1.2 + j, y), str(v), pos="center", size="footnotesize")
        if t > 0:
            for v, _ in CL[BADS[t - 1]]:
                c.rounded_rect(1.2 + v - 0.28, y - 0.24, 1.2 + v + 0.28, y + 0.24, 0.08, color="accent",
                               width=style.CTRL)
        if t < len(BADS):
            c.label((6.8, y), f"C_{{{BADS[t] + 1}}}", pos="center", size="footnotesize", color="accent")
