"""F5, Chapter 1, fig:rgm-macro. The macro copy(r, s) and the nine instructions it stands for (prop:rgm-macro).

Here r = 1 and s = 2 in a program that uses R0 to R2, so the expansion takes the first two fresh registers: z = R3,
which is never increased and stays 0, and t = R4. The block empties R2, moves R1 into R2 and R4, and moves R4 back into
R1; "go to" is dec(3, k). The program checks that the block, run with x in R1 and y in R2, leaves x in R1 and in R2 and
0 in R4, after 2y + 7x + 3 steps, for all x, y <= 6; on x = 3 and y = 2 that is 28 steps.
"""

from f5kit import parse, run, show, trace

from mhb.figlib import FULL, figure

COPY = parse("""
1 dec(2, 3)
2 dec(3, 1)
3 dec(1, 7)
4 inc(2)
5 inc(4)
6 dec(3, 3)
7 dec(4, 10)
8 inc(1)
9 dec(3, 7)
10 halt
""")

for x in range(7):
    for y in range(7):
        tr = trace(COPY, x, y)
        assert tr[-1][0] == 10 and tr[-1][1][1:] == (x, x, 0, 0) and len(tr) - 1 == 2 * y + 7 * x + 3
assert run(COPY, 3, 2)[1] == 28

ALT = ("Left: one macro line, copy(1, 2). An arrow goes right to nine numbered instructions. A brace marks "
       "instructions 1 and 2, empty R2; a brace marks 3 to 6, move R1 into R2 and R4; a brace marks 7 to 9, move R4 "
       "back into R1. The block exits to instruction 10.")


@figure("f5-rgm-macro", size=(FULL, 2.4), alt=ALT)
def macro(c):
    c.view(-2.2, 3.4, -1.45, 1.35)
    c.rounded_rect(-2.1, -0.02, -0.9, 0.32, 0.1, color="accent", width=0.6)
    c.label((-1.5, 0.15), r"\mathrm{copy}(1, 2)", pos="center", size="small")
    c.arrow((-0.85, 0.15), (-0.15, 0.15), width=0.6)
    c.text((-0.5, 0.17), "stands for", pos="above", size="scriptsize", color="muted")
    h = 0.27
    for i, ins in enumerate(COPY[:9]):
        y = 1.15 - h * i
        op, *a = ins
        txt = rf"{i + 1}\quad \mathrm{{{op}}}({', '.join(map(str, a))})"
        if op == "dec" and a[0] == 3:
            txt += rf"\quad \text{{go to }} {a[1]}"
        c.label((0.0, y), txt, pos="right", size="small")
    c.text((0.0, 1.15 - h * 9), "10   (the next line)", pos="right", size="small", color="muted")
    for (i, j, words) in [(0, 1, r"empty $R_2$"), (2, 5, r"move $R_1$ into $R_2$ and $R_4$"),
                          (6, 8, r"move $R_4$ back into $R_1$")]:
        c.brace((1.95, 1.15 - h * i + 0.1), (1.95, 1.15 - h * j - 0.1))
        c.text((2.12, 1.15 - h * (i + j) / 2), words, pos="right", size="footnotesize")
