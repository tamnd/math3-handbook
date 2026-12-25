"""D14, Chapter 4, fig:phie-collapse. The levels of the hierarchy after a collapse at level 2.

The program takes Sigma_2 = Pi_2 and finds with the theorem of the section which classes are equal: from the equality
on level k it gets level k + 1. The classes that stay apart are those below level 2.
"""

from mhb.figlib import WIDE, figure, tint

STOP, SHOWN = 2, 4
equal = {("S", STOP), ("P", STOP)}
for k in range(STOP, SHOWN):   # one level up: Sigma_{k+1} = Sigma_k, Pi_{k+1} = Pi_k and Delta_{k+1} between them
    assert {("S", k), ("P", k)} <= equal
    equal |= {("D", k + 1), ("S", k + 1), ("P", k + 1)}
assert len(equal) == 8 and not any(k < STOP for _, k in equal)

AT = {"P": (0.0, 0.0), "S1": (-1.7, 0.95), "P1": (1.7, 0.95), "D2": (0.0, 1.9), "S2": (0.0, 3.0)}
NAME = {"P": r"\mathrm{P}", "S1": r"\Sigma_1^p", "P1": r"\Pi_1^p", "D2": r"\Delta_2^p",
        "S2": r"\Sigma_2^p = \Pi_2^p = \mathrm{PH}"}
LINES = [("P", "S1"), ("P", "P1"), ("S1", "D2"), ("P1", "D2"), ("D2", "S2")]
HIGH = {"S3": (-1.7, 4.3), "P3": (1.7, 4.3), "S4": (-1.7, 5.3), "P4": (1.7, 5.3)}

ALT = ("A shaded area holds, from below, P, then Sigma 1 on the left and Pi 1 on the right, then Delta 2, and at its "
       "top one class with the text Sigma 2 equals Pi 2 equals PH. Lines go up from each class to the next ones. "
       "Above the area, in gray, are Sigma 3 and Pi 3 and above them Sigma 4 and Pi 4. Dashed arrows go down from "
       "Sigma 4 to Sigma 3, from Pi 4 to Pi 3, and from Sigma 3 and Pi 3 to the class at the top of the area. "
       "Between them is the text equals Sigma 2. Gray texts at the left name the levels. Dots at the top show that "
       "the levels go on.")


@figure("d14-phie-collapse", size=(WIDE, 3.0), alt=ALT)
def collapse(c):
    c.rounded_rect(-2.6, -0.45, 2.6, 3.45, 0.25, color=None, fill=tint("accent", 0.85))
    for a, b in LINES:
        c.segment(AT[a], AT[b], width=0.8)
    c.arrow(HIGH["S4"], (-1.7, 4.6), color="muted", width=0.8, dash="dashed")
    c.arrow(HIGH["P4"], (1.7, 4.6), color="muted", width=0.8, dash="dashed")
    c.arrow(HIGH["S3"], (-0.7, 3.4), color="muted", width=0.8, dash="dashed")
    c.arrow(HIGH["P3"], (0.7, 3.4), color="muted", width=0.8, dash="dashed")
    half = {"P": 0.25, "S1": 0.35, "P1": 0.35, "D2": 0.35, "S2": 1.35}
    for n, (x, y) in AT.items():
        c.rounded_rect(x - half[n], y - 0.27, x + half[n], y + 0.27, 0.08, color=None, fill=tint("accent", 0.85))
        c.label((x, y), NAME[n], pos="center")
    for n, (x, y) in HIGH.items():
        c.rounded_rect(x - 0.35, y - 0.27, x + 0.35, y + 0.27, 0.08, color=None, fill="white")
        c.label((x, y), (r"\Sigma" if n[0] == "S" else r"\Pi") + f"_{n[1]}^p", pos="center", color="muted")
    c.label((0.0, 4.75), r"= \Sigma_2^p", pos="center", color="muted")
    c.label((0.0, 5.75), r"\vdots", pos="center", color="muted")
    for k, y in enumerate((0.0, 0.95, 3.0, 4.3, 5.3)):
        c.text((-4.1, y), f"level {k}", size="footnotesize", color="muted")
    c.view(-4.8, 3.6, -0.5, 6.0)
