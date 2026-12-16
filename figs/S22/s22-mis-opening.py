"""S22, Chapter 11, fig:mis-opening (index.md).

The admission rates of men (hollow points) and of women (filled points) in the six largest departments of Berkeley
in 1973 (Bickel, Hammel and O'Connell 1975). The dashed lines are the rates over all six departments: 44.5% for men
and 30.4% for women. In four departments (A, B, D, F) women had the higher rate.
"""
from mhb.figlib import FULL, figure

from s22_mis_draw import MEN, MEN_IN, UCB, WOMEN, WOMEN_IN

RM = {d: 100 * v[0] / v[1] for d, v in UCB.items()}
RW = {d: 100 * v[2] / v[3] for d, v in UCB.items()}
TM = 100 * MEN_IN / MEN
TW = 100 * WOMEN_IN / WOMEN
assert round(TM, 1) == 44.5 and round(TW, 1) == 30.4
assert [d for d in UCB if RW[d] > RM[d]] == ["A", "B", "D", "F"]
assert [round(RM[d], 1) for d in UCB] == [62.1, 63.0, 36.9, 33.1, 27.7, 5.9]
assert [round(RW[d], 1) for d in UCB] == [82.4, 68.0, 34.1, 34.9, 23.9, 7.0]


@figure("s22-mis-opening", size=(FULL, 2.4), aspect="auto", alt="Admission rates for six departments A to F. In A, men 62 percent and women 82 percent; in B, 63 and 68; in C, 37 and 34; in D, 33 and 35; in E, 28 and 24; in F, 6 and 7. Dashed lines mark the rates over all six departments: 44.5 percent for men and 30.4 percent for women.")
def opening(c):
    c.axes(0, 7.6, 0, 92, xlabel="", ylabel="", xticks=[1, 2, 3, 4, 5, 6], xticklabels=list(UCB),
           yticks=[20, 40, 60, 80], origin=(0, 0), zero="")
    for i, d in enumerate(UCB, start=1):
        c.helper((i, RM[d]), (i, RW[d]))
        c.point((i - 0.08, RM[d]), hollow=True, r=2.2)
        c.point((i + 0.08, RW[d]), color="accent", r=2.2)
    c.segment((0, TM), (6.5, TM), color="ink", dash="dashed", width=0.8)
    c.segment((0, TW), (6.5, TW), color="accent", dash="dashed", width=0.8)
    c.text((6.5, TM), r"men, all six: 44.5\%", pos="right", size="footnotesize")
    c.text((6.5, TW), r"women, all six: 30.4\%", pos="right", size="footnotesize")
    c.text((0, 93), r"\% admitted", pos="above right", size="footnotesize")
    c.text((7.6, 2), "department", pos="above left", size="footnotesize")
    c.point((4.6, 86), hollow=True, r=2.2)
    c.text((4.6, 86), "men", pos="right", size="footnotesize")
    c.point((4.6, 76), color="accent", r=2.2)
    c.text((4.6, 76), "women", pos="right", size="footnotesize")
