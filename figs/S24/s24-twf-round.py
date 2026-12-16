"""S24, Chapter 1, fig:twf-round (04-twf-corners-steps.md, ex:twf-round).

Rounding to the nearest whole number, r(x) = floor(x + 1/2), for -0.5 <= x < 3.5. It is the floor staircase moved
1/2 to the left: each step runs from n - 1/2 (filled) to n + 1/2 (open). The thin dashed line is y = x; the steps
stay within 1/2 of it. Marked: r(1.3) = 1 and r(2.5) = 3.
"""
import math

from mhb.figlib import WIDE, figure

r = lambda x: math.floor(x + 0.5)
assert r(1.3) == 1 and r(2.5) == 3 and r(2.49) == 2 and r(-0.2) == 0
assert all(abs(r(x) - x) <= 0.5 for x in [k / 10 for k in range(-5, 35)])

ALT = ("A staircase of four horizontal steps at heights 0, 1, 2 and 3. The step at height n runs from n - 1/2, "
       "with a filled dot, to n + 1/2, with an open dot. A thin dashed line y = x runs through the middle of each "
       "step. The points (1.3, 1) and (2.5, 3) are marked.")


@figure("s24-twf-round", size=(WIDE * 0.7, 2.2), aspect="auto", alt=ALT)
def rounding(c):
    c.view(-0.9, 4.1, -0.7, 3.8)
    c.axes(-0.6, 3.6, 0, 3.4, xticks=[0.5, 1, 1.5, 2, 2.5, 3, 3.5],
           xticklabels=["", "1", "", "2", "", "3", ""], yticks=[1, 2, 3])
    c.segment((-0.5, -0.5), (3.5, 3.5), color="muted", dash="dashed", width=0.5)
    for n in range(0, 4):
        c.segment((n - 0.5, n), (n + 0.5, n), color="accent", width=1.2)
        c.point((n - 0.5, n), color="accent")
        c.point((n + 0.5, n), color="accent", hollow=True)
    c.point((1.3, 1), "(1.3, 1)", pos="below right", size="scriptsize")
    c.point((2.5, 3), "(2.5, 3)", pos="above left", size="scriptsize")
    c.label((3.5, 3.5), "y = x", pos="right", size="footnotesize", color="muted")
