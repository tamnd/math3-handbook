"""S22, Chapter 5, fig:zsc-opening (index.md).

Invented scores of a class of 20 in two tests. Maths: mean 60, SD 10; Lan has 70. English: mean 72, SD 4; Lan has 80.
Lan is one SD above the mean in maths and two SDs above it in English.
"""
from mhb.figlib import FULL, figure

from s22_zsc_draw import dots, mean_sd

MATHS = [41, 50, 50, 51, 53, 54, 54, 55, 56, 58, 60, 61, 61, 62, 66, 67, 70, 70, 75, 86]
ENGLISH = [66, 66, 67, 68, 68, 69, 71, 71, 71, 72, 72, 73, 73, 73, 74, 74, 74, 78, 80, 80]
assert mean_sd(MATHS) == (60, 10)
assert mean_sd(ENGLISH) == (72, 4)
DY = 0.9


def panel(c, xs, lo, hi, ticks, m, s, lan):
    c.axes(lo, hi, 0, 4.3, xlabel="", ylabel="", xticks=ticks, yticks=(), origin=(lo, 0), zero="", over=1)
    dots(c, xs, 0.7, DY, special=[lan])
    c.helper((m, 0), (m, 3.9))
    c.label((m, 3.9), r"\bar{x} = %d" % m, pos="above", size="footnotesize")
    c.segment((m, 3.3), (m + s, 3.3), color="muted", arrow="<->")
    c.label((m + s / 2, 3.3), r"\sigma = %d" % s, pos="above", size="footnotesize")
    c.text((lan, 0.7 + (xs.count(lan) - 1) * DY), "Lan", pos="above", size="footnotesize", color="accent")


@figure("s22-zsc-opening", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Two dot plots of 20 test scores. (a) Maths, from 41 to 86, mean 60 and standard deviation 10; Lan's score 70 is marked. (b) English, from 66 to 80, mean 72 and standard deviation 4; Lan's score 80 is marked, near the right end.")
def opening(a, b):
    panel(a, MATHS, 38, 90, [40, 50, 60, 70, 80, 90], 60, 10, 70)
    a.caption = "maths"
    panel(b, ENGLISH, 64, 82, [64, 68, 72, 76, 80], 72, 4, 80)
    b.caption = "English"
