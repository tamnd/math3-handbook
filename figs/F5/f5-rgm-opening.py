"""F5, Chapter 1, fig:rgm-opening. The run of the addition program on the input 3 and 2.

Left, the program of prop:rgm-add; right, its trace: the configuration after each step t, that is the number l of the
next instruction and the registers R0, R1, R2. The cells of a register that the step changed are shaded. The program
checks that the run halts after 17 = 3 * 3 + 3 * 2 + 2 steps with 5 in R0, and that each step changes at most one
register.
"""

from f5kit import ADD, show, table, trace

from mhb.figlib import FULL, figure, tint

TR = trace(ADD, 3, 2)
assert len(TR) - 1 == 17 == 3 * 3 + 3 * 2 + 2 and TR[-1][1][0] == 5 and TR[-1][0] == 7
for a, b in zip(TR, TR[1:]):
    assert sum(x != y for x, y in zip(a[1], b[1])) <= 1
HALF_ROWS = 9
ROW, COL = 0.19, [0.34, 0.3, 0.36, 0.36, 0.36]

ALT = ("Left, the seven numbered instructions of the addition program. Right, two tables side by side with the "
       "columns t, l (the next instruction), R0, R1 and R2, for the steps 0 to 8 and 9 to 17. R1 counts down from 3 to 0 while R0 counts "
       "up, then R2 counts down from 2 to 0 while R0 goes on to 5. The run ends at step 17 at instruction 7, halt.")


@figure("f5-rgm-opening", size=(FULL, 2.15), alt=ALT)
def opening(c):
    top = HALF_ROWS * ROW + ROW
    c.text((0.0, top + 0.05), "the program", pos="right", color="accent")
    for j, ins in enumerate(ADD):
        c.label((0.05, top - 0.32 - 0.24 * j), rf"{j + 1}\quad \mathrm{{{show(ins).split('(')[0]}}}"
                + (f"({show(ins).split('(')[1]}" if "(" in show(ins) else ""), pos="right", size="small")
    c.text((1.75, top + 0.05), "the trace on the input 3, 2", pos="right", color="accent")
    head = ["t", r"\ell", "R_0", "R_1", "R_2"]
    for part in range(2):
        rows = [head]
        for t in range(part * HALF_ROWS, (part + 1) * HALF_ROWS):
            l, regs = TR[t]
            rows.append([str(t), str(l)] + [str(v) for v in regs[:3]])

        def shade(i, j, part=part):
            t = part * HALF_ROWS + i - 1
            if i == 0 or j < 2 or t == 0:
                return None
            return tint("accent", 0.75) if TR[t][1][j - 2] != TR[t - 1][1][j - 2] else None
        table(c, 1.75 + part * 1.85, top - 0.12, COL, ROW, rows, shade=shade)
