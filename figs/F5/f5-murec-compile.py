"""F5, Chapter 4, fig:murec-compile. The register program compiled from the term for multiplication, block by block.

mult = Rec(zero, add(proj^3_1, proj^3_3)) has two arguments, so alg:murec-compile gives the macro program of seven
lines with y in R2, the counter in R3 and the value in R4. The program compiles the term as examples/F5/mu does
(f5kit), expands the macro program with ExpandK, and checks the instruction numbers of the seven blocks that the
caption states, the 583 instructions, and the run on 3, 2: the value 6 after 2440 steps, with the registers R0 to R56.
"""

from f5kit import M_MULT, expand_blocks, m_compile, m_macro, max_reg, run

from mhb.figlib import FULL, figure, tint

MAC = m_macro(M_MULT)
BLOCKS = expand_blocks(MAC, 2)
START = [1]
for b in BLOCKS:
    START.append(START[-1] + len(b))
SPANS = [(START[j], START[j + 1] - 1) for j in range(len(BLOCKS))]
assert SPANS == [(1, 23), (24, 24), (25, 571), (572, 572), (573, 573), (574, 582), (583, 583)]
PROG = m_compile(M_MULT)
assert len(PROG) == 583 and max_reg(PROG) == 56 and run(PROG, 3, 2) == (True, 2440, 6)
assert [line[0] for line in MAC] == ["call", "plain", "call", "plain", "goto", "copy", "plain"]

LINES = [r"R_4 \leftarrow \operatorname{zero}(R_1)", r"\mathrm{dec}(2, 6)",
         r"R_4 \leftarrow G(R_1, R_3, R_4)", r"\mathrm{inc}(3)", r"\mathrm{goto}\ 2", r"\mathrm{copy}(4, 0)",
         r"\mathrm{halt}"]
ALT = ("A table of seven rows: the lines of the macro program for multiplication and the instructions of the "
       "expansion that each line becomes. Line 1, R4 gets zero of R1, is instructions 1 to 23. Line 2, dec(2, 6), is "
       "instruction 24. Line 3, R4 gets G of R1, R3, R4, is instructions 25 to 571, a bar much longer than the "
       "others. Line 4, inc(3), is 572; line 5, goto 2, is 573; line 6, copy(4, 0), is 574 to 582; line 7, halt, is "
       "583.")


@figure("f5-murec-compile", size=(FULL, 2.4), alt=ALT)
def compile_(c):
    c.view(-0.1, 6.6, -2.35, 0.3)
    c.text((0.0, 0.15), "line of the macro program", pos="right", size="footnotesize", color="accent")
    c.text((2.55, 0.15), "instructions", pos="right", size="footnotesize", color="accent")
    c.text((3.75, 0.15), "share of the 583 instructions", pos="right", size="footnotesize", color="accent")
    h = 0.3
    for j, (a, b) in enumerate(SPANS):
        y = -0.15 - h * j
        c.label((0.0, y), rf"{j + 1}\quad " + LINES[j], pos="right", size="footnotesize")
        c.label((2.55, y), f"{a}" if a == b else rf"{a} \text{{ to }} {b}", pos="right", size="footnotesize")
        w = max(2.7 * (b - a + 1) / 583, 0.02)
        c.path([(3.75, y - 0.09), (3.75 + w, y - 0.09), (3.75 + w, y + 0.09), (3.75, y + 0.09)], closed=True,
               color=None, fill=tint("accent", 0.55 if j == 2 else 0.75))
    c.text((0.0, -2.25), "Line 3 calls the step, whose program itself calls the program for addition.", pos="right",
           size="scriptsize", color="muted")
