"""C21, Chapter 2, fig:zsum-opening. The optimal strategy in hide and seek with three boxes.

The find probabilities are d = (1, 1/2, 1/3). The optimal strategy puts on box i a probability proportional to
1/d_i, which gives (1/6, 1/3, 1/2). The program checks that these numbers sum to 1, that d_i y_i = 1/6 for each box,
and that 1/6 = 1/(1/d_1 + 1/d_2 + 1/d_3).
"""

from fractions import Fraction as F

from mhb.figlib import figure

d = [F(1), F(1, 2), F(1, 3)]
total = sum(1 / di for di in d)
y = [(1 / di) / total for di in d]
assert y == [F(1, 6), F(1, 3), F(1, 2)] and sum(y) == 1
assert all(di * yi == F(1, 6) for di, yi in zip(d, y)) and 1 / total == F(1, 6)

LABELS = [r"\tfrac16", r"\tfrac13", r"\tfrac12"]
DLAB = ["d_1 = 1", r"d_2 = \tfrac12", r"d_3 = \tfrac13"]

ALT = ("A bar chart over the three boxes 1, 2 and 3. For each box an accent bar shows the probability of the optimal "
       "strategy, 1/6, 1/3 and 1/2, and a thinner gray bar beside it shows the find probability d_i y_i of a search "
       "of that box, which is 1/6 for all three boxes. A dashed line marks the height 1/6.")


@figure("c21-zsum-opening", size=(4.6, 2.1), aspect="auto", alt=ALT)
def opening(p):
    p.axes(0.4, 3.7, 0, 0.56, xlabel="", ylabel="", xticks=(1, 2, 3), yticks=(1 / 6, 1 / 3, 1 / 2),
           xticklabels=tuple(DLAB), yticklabels=tuple(LABELS), over=0.02)
    p.segment((0.4, 1 / 6), (3.6, 1 / 6), color="muted", width=0.6, dash="dashed")
    for i, (yi, lab) in enumerate(zip(y, LABELS)):
        c = i + 1
        h = float(yi)
        p.region([(c - 0.28, 0), (c + 0.02, 0), (c + 0.02, h), (c - 0.28, h)], color="accent")
        p.segment((c - 0.28, h), (c + 0.02, h), color="accent", width=1.0)
        p.label((c - 0.13, h), lab, pos="above", color="accent", gap=2, size="footnotesize")
        p.region([(c + 0.08, 0), (c + 0.22, 0), (c + 0.22, 1 / 6), (c + 0.08, 1 / 6)], color="ink")
        p.label((c + 0.15, 1 / 6), r"d_{%d} y_{%d}" % (c, c), pos="above", gap=2, size="footnotesize")
