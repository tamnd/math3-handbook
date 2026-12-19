"""F5, Chapter 6, fig:halt-numbering. The programs P_0 to P_19 and the functions they compute.

The program decodes each number (f5kit.program_of), runs the program on the inputs 0 to 20 and checks that the
output does not depend on the input, so that the function is the constant printed in the table. P_0 is the empty
program, which halts at once with R_0 = 0.
"""

from f5kit import program_of, run, show, table

from mhb.figlib import FULL, figure

ROWS = []
for e in range(20):
    p = program_of(e)
    outs = {run(p, x)[2] for x in range(21)}
    assert all(run(p, x)[0] for x in range(21)) and len(outs) == 1
    text = r",\ ".join(r"\mathrm{" + show(i).replace(", ", r",\,") + "}" for i in p) or r"\text{(empty)}"
    ROWS.append([str(e), text, rf"x \mapsto {outs.pop()}"])
assert ROWS[2][2] == r"x \mapsto 1" and ROWS[9][2] == r"x \mapsto 2"

ALT = ("Two tables of ten rows, with the columns e, the program P_e and the function it computes. The programs are: "
       "0 empty; 1 halt; 2 inc(0); 3 halt, halt; 4 dec(0, 0); 5 inc(0), halt; 6 halt, inc(0); 7 inc(1); 8 dec(0, 0), "
       "halt; 9 inc(0), inc(0); 10 halt, halt, halt; 11 dec(1, 0); 12 inc(1), halt; 13 dec(0, 0), inc(0); 14 inc(0), "
       "halt, halt; 15 halt, dec(0, 0); 16 inc(2); 17 dec(1, 0), halt; 18 inc(1), inc(0); 19 dec(0, 0), halt, halt. "
       "Each computes a constant: 1 for 2, 5, 14 and 18, 2 for 9, and 0 for the others.")


@figure("f5-halt-numbering", size=(FULL, 2.5), alt=ALT)
def numbering(c):
    head = ["e", "P_e", r"\varphi_e"]
    w = [0.35, 1.95, 0.7]
    c.view(-0.05, 6.15, -3.35, 0.05)
    table(c, 0.0, 0.0, w, 0.3, [head] + ROWS[:10])
    table(c, 3.15, 0.0, w, 0.3, [head] + ROWS[10:])
