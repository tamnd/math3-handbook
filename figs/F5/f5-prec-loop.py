"""F5, Chapter 3, fig:prec-loop. A LOOP program for the factorial beside its primitive recursive definition.

Left, the program FactL of examples/F5/prec, of depth 3. Right, fact(0) = 1, fact(y + 1) = mult(y + 1, fact(y)), and
the registers R_2 and R_0 after each pass of the outer loop on the input 4: (1, 1), (2, 2), (3, 6), (4, 24). The
outer loop is the recursion on y, and the two inner loops are the multiplication. The program runs FactL with an
interpreter that follows alg:prec-loop, checks it against the factorial for x <= 7, and checks the 63 steps on 4.
"""

import math

from mhb.figlib import FULL, figure, tint

# ("zero", r), ("inc", r), ("copy", r, s), ("loop", r, body)
FACT = [("zero", 0), ("inc", 0), ("zero", 2),
        ("loop", 1, [("inc", 2), ("copy", 3, 0), ("zero", 0), ("loop", 2, [("loop", 3, [("inc", 0)])])])]


def run(p, r, log=None, depth=0):
    steps = 0
    for ins in p:
        steps += 1
        if ins[0] == "zero":
            r[ins[1]] = 0
        elif ins[0] == "inc":
            r[ins[1]] += 1
        elif ins[0] == "copy":
            r[ins[1]] = r[ins[2]]
        else:
            for _ in range(r[ins[1]]):
                steps += run(ins[2], r, log, depth + 1)
                if log is not None and depth == 0:
                    log.append((r[2], r[0]))
    return steps


assert all(run(FACT, r := [0, x, 0, 0]) and r[0] == math.factorial(x) for x in range(8))
LOG = []
STEPS = run(FACT, [0, 4, 0, 0], LOG)
assert LOG == [(1, 1), (2, 2), (3, 6), (4, 24)] and STEPS == 63

LINES = [r"R_0 \leftarrow 0", r"R_0 \leftarrow R_0 + 1", r"R_2 \leftarrow 0", r"\mathrm{LOOP}\ R_1\ \mathrm{DO}",
         r"\quad R_2 \leftarrow R_2 + 1", r"\quad R_3 \leftarrow R_0", r"\quad R_0 \leftarrow 0",
         r"\quad \mathrm{LOOP}\ R_2\ \mathrm{DO}", r"\quad\quad \mathrm{LOOP}\ R_3\ \mathrm{DO}",
         r"\quad\quad\quad R_0 \leftarrow R_0 + 1", r"\quad\quad \mathrm{END}", r"\quad \mathrm{END}", r"\mathrm{END}"]

ALT = ("Left, a LOOP program of 13 lines: R0 gets 1, R2 gets 0, and a loop on R1 adds 1 to R2, copies R0 to R3, sets "
       "R0 to 0, and adds R2 times R3 to R0 by two nested loops. Right, the definition fact(0) = 1, fact(y + 1) = "
       "mult(y + 1, fact(y)), and a table of R2 and R0 after each pass on the input 4: 1 and 1, 2 and 2, 3 and 6, "
       "4 and 24.")


@figure("f5-prec-loop", size=(FULL, 2.6), alt=ALT)
def loop(c):
    c.view(-0.1, 6.4, -2.75, 0.2)
    for i, line in enumerate(LINES):
        c.label((0.0, -0.2 * i), line, pos="right", size="footnotesize",
                color="accent" if i in (3, 12) else "ink")
    c.path([(-0.05, -0.2 * 3 - 0.1), (-0.05, -0.2 * 12 + 0.1)], color="accent", width=0.8)
    c.label((3.2, 0.0), r"\operatorname{fact}(0) = 1", pos="right", size="small")
    c.label((3.2, -0.35), r"\operatorname{fact}(y + 1) = \operatorname{mult}(y + 1, \operatorname{fact}(y))",
            pos="right", size="small")
    c.label((3.2, -0.8), r"\text{after each pass, on the input } R_1 = 4:", pos="right", size="footnotesize")
    for i, (a, b) in enumerate([("y + 1 = R_2", r"\operatorname{fact}(y + 1) = R_0")] + [(str(a), str(b)) for a, b in LOG]):
        y = -1.1 - 0.26 * i
        if i == 0:
            c.path([(3.3, y - 0.13), (6.1, y - 0.13)], color="light", width=0.4)
        c.label((3.9, y), a, pos="center", size="footnotesize")
        c.label((5.2, y), b, pos="center", size="footnotesize", color="accent" if i == 4 else "ink")
    c.label((3.2, -2.55), r"\text{63 instructions in all; loop depth } 3", pos="right", size="footnotesize",
            color="muted")
