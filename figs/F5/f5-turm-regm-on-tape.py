"""F5, Chapter 2, fig:turm-regm-on-tape. The registers of a register machine on the tape of a Turing machine.

The machine of thm:turm-simulates-regm keeps R_0, ..., R_m in unary between separators: $ 1^{r_0} # 1^{r_1} # ... #.
The figure shows the registers (3, 2, 0, 1) and, below, the tape after inc(2): the block of R_2 gets a 1 and the rest
of the tape moves one cell to the right. The program builds both tapes from the registers and checks that the second
is the first with a 1 put in at the start of the block of R_2.
"""

from f5kit import tape_row

from mhb.figlib import FULL, figure


def tape_of(regs):
    return "$" + "".join("1" * r + "#" for r in regs)


REGS = [3, 2, 0, 1]
T1, T2 = tape_of(REGS), tape_of([3, 2, 1, 1])
at = len("$" + "111#" + "11#")
assert T2 == T1[:at] + "1" + T1[at:]

ALT = ("Two tapes. The first holds $ 1 1 1 # 1 1 # # 1 #, with braces under the blocks labelled R0 = 3, R1 = 2, "
       "R2 = 0 and R3 = 1. The second, after inc(2), holds $ 1 1 1 # 1 1 # 1 # 1 #: a 1 is put in at the start of "
       "the block of R2, and the cells to its right have moved one place.")


@figure("f5-turm-regm-on-tape", size=(FULL, 1.75), alt=ALT)
def regm_on_tape(c):
    cw, rh, x0 = 0.3, 0.3, 0.9
    c.text((0.0, 0.85), "registers", pos="right", size="small", color="accent")
    tape_row(c, x0, 1.0, [{"$": r"\$", "#": r"\#"}.get(ch, ch) for ch in T1], cw, rh, head=None)
    start = 1
    for r, v in enumerate(REGS):
        a = x0 + start * cw
        b = a + max(v, 0) * cw
        mid = (a + b) / 2 if v else a + 0.0
        c.label((mid if v else a, 0.58), rf"R_{r} = {v}", pos="center", size="scriptsize")
        if v:
            c.brace((b - 0.02, 0.68), (a + 0.02, 0.68), amplitude=3)
        start += v + 1
    c.text((0.0, 0.05), "after inc(2)", pos="right", size="small", color="accent")
    tape_row(c, x0, 0.2, [{"$": r"\$", "#": r"\#"}.get(ch, ch) for ch in T2], cw, rh, head=at)
