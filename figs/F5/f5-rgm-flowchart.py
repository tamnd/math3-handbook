"""F5, Chapter 1, fig:rgm-flowchart. The flowchart of the multiplication program of prop:rgm-mult.

A test box asks whether a register holds 0; its arrow "no" subtracts 1 from the register. The inner loop on the left
moves R2 into R0 and R3, the inner loop on the right moves R3 back into R2, and the outer loop runs once for each
unit of R1. The small numbers are the instructions of the program that each box stands for. The program checks that
the run on 3 and 4 halts with 12 after 94 = 3 (7 * 4 + 3) + 1 steps, and that every run on x, y <= 6 halts with xy
after x (7y + 3) + 1 steps.
"""

from f5kit import MULT, run

from mhb.figlib import WIDE, figure, tint

assert run(MULT, 3, 4) == (True, 94, 12)
for x in range(7):
    for y in range(7):
        assert run(MULT, x, y) == (True, x * (7 * y + 3) + 1, x * y)

ALT = ("A flowchart. From start, an arrow goes to a test box R1 = 0?. Its arrow yes goes down to halt; its arrow no, "
       "subtract 1 from R1, goes right to a test box R2 = 0?. From there no goes down to a box add 1 to R0 and R3, "
       "which goes back up; yes goes right to a test box R3 = 0?. From there no goes down to a box add 1 to R2, "
       "which goes back up; yes goes along the top back to the first test.")


def node(c, x0, y0, x1, y1, text, num, test=False):
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="accent" if test else "ink", width=0.6,
                   fill=tint("accent", 0.88) if test else "white")
    c.label(((x0 + x1) / 2, (y0 + y1) / 2), text, pos="center", size="small")
    if test:
        c.label((x0 + 0.03, y1 - 0.02), num, pos="below right", size="scriptsize", color="muted", gap=0.5)
    else:
        c.label((x1 + 0.03, (y0 + y1) / 2), num, pos="right", size="scriptsize", color="muted", gap=0.5)


@figure("f5-rgm-flowchart", size=(WIDE, 2.15), alt=ALT)
def flowchart(c):
    y0, y1 = 1.25, 1.6
    c.rounded_rect(-1.0, 1.3, -0.4, 1.55, 0.12, color="ink", width=0.6)
    c.text((-0.7, 1.425), "start", size="small")
    c.arrow((-0.4, 1.425), (0.08, 1.425), width=0.6)
    node(c, 0.1, y0, 1.1, y1, r"R_1 = 0?", "1", test=True)
    node(c, 0.25, 0.1, 0.95, 0.4, r"\mathrm{halt}", "9")
    c.arrow((0.6, y0), (0.6, 0.42), width=0.6)
    c.text((0.63, 0.82), "yes", pos="right", size="footnotesize")
    c.arrow((1.1, 1.425), (1.78, 1.425), width=0.6)
    c.label((1.44, 1.43), r"\text{no, } R_1 - 1", pos="above", size="footnotesize")
    node(c, 1.8, y0, 2.8, y1, r"R_2 = 0?", "2", test=True)
    node(c, 1.65, 0.1, 2.95, 0.4, r"R_0 + 1,\ R_3 + 1", "3-5")
    c.arrow((2.1, y0), (2.1, 0.42), width=0.6)
    c.label((2.07, 0.82), r"\text{no, } R_2 - 1", pos="left", size="footnotesize")
    c.arrow((2.5, 0.4), (2.5, y0 - 0.02), width=0.6)
    c.arrow((2.8, 1.425), (3.48, 1.425), width=0.6)
    c.text((3.14, 1.43), "yes", pos="above", size="footnotesize")
    node(c, 3.5, y0, 4.5, y1, r"R_3 = 0?", "6", test=True)
    node(c, 3.6, 0.1, 4.4, 0.4, r"R_2 + 1", "7-8")
    c.arrow((3.8, y0), (3.8, 0.42), width=0.6)
    c.label((3.77, 0.82), r"\text{no, } R_3 - 1", pos="left", size="footnotesize")
    c.arrow((4.2, 0.4), (4.2, y0 - 0.02), width=0.6)
    c.path([(4.0, y1), (4.0, 2.0), (0.6, 2.0)], width=0.6)
    c.arrow((0.6, 2.0), (0.6, y1 + 0.02), width=0.6)
    c.text((2.3, 2.0), "yes", pos="above", size="footnotesize")
