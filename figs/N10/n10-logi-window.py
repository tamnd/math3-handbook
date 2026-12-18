"""N10, Chapter 7, fig:logi-window. The window of period three of the logistic family, magnified.

(a) The bifurcation diagram on 3.82 <= mu <= 3.86, drawn as in fig:logi-opening (alg:logi-diagram). At
mu = 1 + sqrt 8 = 3.82843 the graph of f^3 touches the diagonal and a pair of 3-cycles is born, one attracting. The
attracting cycle doubles to period 6 near 3.8415, a cascade follows, and near 3.857 the bands open out again.
(b) The middle branch of the window, 0.44 <= x <= 0.56, which repeats the cascade of fig:logi-opening in small.
The program checks that the orbit of 1/2 settles on period 3 at mu = 3.835 and on period 6 at 3.845, and that just
below 1 + sqrt 8 no period up to 64 shows.
"""

import math

from logikit import diagram, draw_diagram, period

from mhb.figlib import FULL, figure

W = 1 + math.sqrt(8)
assert period(3.835) == 3 and period(3.845) == 6 and period(W - 1e-3) == 0
M0, M1 = 3.82, 3.86
COLS_A = diagram(M0, M1, 0.0, 1.0, 180, 110, keep=3000)
Y0, Y1 = 0.44, 0.56
COLS_B = diagram(3.8288, 3.86, Y0, Y1, 160, 90, keep=3000)
SA, SB = 25.0, 31.25 * 1.0      # the stretch of mu in the two panels
SYB = 1 / (Y1 - Y0)

ALT = ("Two bifurcation diagrams. Left: the parameter from 3.82 to 3.86; shaded bands on the left stop at 1 plus "
       "the square root of 8, where three thin branches start; each branch splits in two and then again, and near "
       "3.857 the shaded bands return. Right: the middle branch magnified, which splits in the same way as the "
       "whole diagram of the opening figure.")


@figure("n10-logi-window", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def window(a, b):
    a.view(SA * M0 - 0.06, SA * M1 + 0.12, -0.12, 1.1)
    draw_diagram(a, COLS_A, M0, M1, 0.0, 1.0, 110, sx=SA)
    a.axes(SA * M0, SA * M1, 0, 1, xlabel=r"\mu", ylabel="x", xticks=[SA * W, SA * 3.85],
           xticklabels=[r"1+\sqrt{8}", "3.85"], yticks=[0.5, 1], origin=(SA * M0, 0), zero="", over=0.05)
    a.helper((SA * W, 0), (SA * W, 1))
    a.caption = "the window"
    b.view(SB * 3.8288 - 0.06, SB * M1 + 0.12, -0.12, 1.1)
    draw_diagram(b, COLS_B, 3.8288, M1, Y0, Y1, 90, sx=SB, sy=SYB)
    b.view(SB * 3.8288 - 0.06, SB * M1 + 0.12, SYB * Y0 - 0.12, SYB * Y1 + 0.1)
    b.axes(SB * 3.8288, SB * M1, SYB * Y0, SYB * Y1, xlabel=r"\mu", ylabel="x", xticks=[SB * 3.84, SB * 3.85],
           xticklabels=["3.84", "3.85"], yticks=[SYB * 0.5], yticklabels=["0.5"], origin=(SB * 3.8288, SYB * Y0),
           zero="", over=0.05)
    b.caption = r"its middle branch"
