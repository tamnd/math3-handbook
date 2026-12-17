"""F5, Chapter 1, fig:rgm-instructions. The three instructions of a register machine (def:rgm-program).

Each instruction is a box, numbered j in the program. An increment adds 1 to its register and goes on to the
instruction j + 1. A decrement has two exits: if the register holds a positive number it subtracts 1 and goes on to
j + 1, and if the register holds 0 it jumps to instruction k. A halt has no exit. The program checks the three rules
against one step of the machine of f5kit on small examples.
"""

from f5kit import step

from mhb.figlib import FULL, figure, tint

# inc(1) as instruction 1 of a program; dec(1, 5) as instruction 1, from R1 = 2 and from R1 = 0
assert step([("inc", 1)], (1, (0, 4))) == (2, (0, 5))
assert step([("dec", 1, 5)], (1, (0, 2))) == (2, (0, 1))
assert step([("dec", 1, 5)], (1, (0, 0))) == (5, (0, 0))

ALT = ("Three panels. Left: a box inc(r) at place j, with one arrow down to place j + 1 labelled R_r plus 1. "
       "Middle: a box dec(r, k) at place j with two arrows, one down to j + 1 labelled R_r greater than 0, subtract "
       "1, and one to the right to k labelled R_r equal to 0. Right: a box halt with no arrow out, labelled stop.")


def instr(c, text, j):
    c.rounded_rect(-0.55, 0.0, 0.55, 0.36, 0.1, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.label((0.0, 0.18), text, pos="center", size="small")
    c.label((-0.6, 0.18), j, pos="left", size="footnotesize", color="muted")
    c.arrow((0.0, 0.7), (0.0, 0.38), width=0.6)


@figure("f5-rgm-instructions", size=(FULL, 1.45), panels=3, share=True, alt=ALT)
def instructions(a, b, h):
    for c in (a, b, h):
        c.view(-1.1, 1.6, -1.05, 0.75)
    instr(a, r"\mathrm{inc}(r)", "j")
    a.arrow((0.0, -0.02), (0.0, -0.7), width=0.6)
    a.label((0.0, -0.85), "j + 1", pos="center", size="small")
    a.label((0.05, -0.36), r"R_r + 1", pos="right", size="footnotesize")
    instr(b, r"\mathrm{dec}(r, k)", "j")
    b.arrow((0.0, -0.02), (0.0, -0.7), width=0.6)
    b.label((0.0, -0.85), "j + 1", pos="center", size="small")
    b.label((0.05, -0.36), r"R_r > 0\text{: } R_r - 1", pos="right", size="footnotesize")
    b.arrow((0.57, 0.18), (1.25, 0.18), width=0.6)
    b.label((1.33, 0.18), "k", pos="right", size="small")
    b.label((0.9, 0.2), r"R_r = 0", pos="above", size="footnotesize")
    instr(h, r"\mathrm{halt}", "j")
    h.text((0.0, -0.36), "stop", pos="center", size="footnotesize", color="muted")
