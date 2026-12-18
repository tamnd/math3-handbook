"""F5, Chapter 6, fig:halt-diagonal. The program D of the proof of thm:halt-halting.

D runs the supposed decider of K on its input e, loops when the answer is yes and halts with 0 when it is no. The
figure has no numbers to check: it is the case analysis of the proof, with its two rows for the input d.
"""

from f5kit import box

from mhb.figlib import FULL, figure

ALT = ("A diagram of D. The input e goes into a box: does P_e halt on e? An arrow yes leads to a box Loop, never "
       "halt; an arrow no leads to a box halt with output 0. A dashed frame around the three boxes is labelled D = "
       "P_d. Below, two lines: if the answer on d is yes, then P_d halts on d, but D loops; if the answer is no, then "
       "P_d does not halt on d, but D halts.")


@figure("f5-halt-diagonal", size=(FULL, 1.9), alt=ALT)
def diagonal(c):
    c.view(-0.75, 6.1, -0.45, 2.2)
    c.text((0.36, 1.2), "input $e$", pos="left", size="footnotesize")
    c.arrow((0.4, 1.2), (0.8, 1.2), width=0.6)
    box(c, 0.8, 0.9, 2.8, 1.5, "decider: does $P_e$ halt on $e$?", accent=True, size="footnotesize")
    c.arrow((2.8, 1.35), (3.6, 1.6), width=0.6)
    c.text((3.15, 1.6), "yes", pos="above", size="scriptsize")
    box(c, 3.6, 1.4, 5.4, 1.8, "Loop: never halt", size="footnotesize")
    c.arrow((2.8, 1.05), (3.6, 0.8), width=0.6)
    c.text((3.15, 0.8), "no", pos="below", size="scriptsize")
    box(c, 3.6, 0.6, 5.4, 1.0, "halt with output $0$", size="footnotesize")
    c.rounded_rect(0.65, 0.45, 5.6, 1.95, 0.12, color="muted", width=0.5, dash="dashed")
    c.label((5.6, 1.95), r"D = P_d", pos="above left", size="footnotesize", color="muted")
    c.text((2.95, 0.12), "on $d$, yes: $P_d$ halts on $d$, but $D$ loops", size="footnotesize")
    c.text((2.95, -0.25), "on $d$, no: $P_d$ does not halt on $d$, but $D$ halts", size="footnotesize")
