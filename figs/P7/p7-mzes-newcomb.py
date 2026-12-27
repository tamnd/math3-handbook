"""P7, Chapter 5, fig:mzes-newcomb. The 66 passage times of light of 1882 as stacked dots, from the table in Section 5.1,
which has them from Table 5 of Stigler 1977. The program computes the three estimates 26.21, 27 and 27.75.
"""

from mhb.figlib import FULL, figure

COUNTS = {-44: 1, -2: 1, 16: 2, 19: 1, 20: 1, 21: 2, 22: 2, 23: 3, 24: 5, 25: 5, 26: 5, 27: 6, 28: 7, 29: 5, 30: 3, 31: 2,
          32: 5, 33: 2, 34: 1, 36: 4, 37: 1, 39: 1, 40: 1}
DATA = sorted(v for v, m in COUNTS.items() for _ in range(m))
MEAN = sum(DATA) / len(DATA)
MEDIAN = (DATA[32] + DATA[33]) / 2
REST = [v for v in DATA if v > 0]
MEAN64 = sum(REST) / len(REST)
assert len(DATA) == 66 and len(REST) == 64
assert abs(MEAN - 26.21) < 5e-3 and MEDIAN == 27 and abs(MEAN64 - 27.75) < 1e-12

ALT = ("(a) Stacked dots for 66 values. One dot is at -44, one at -2, and the other 64 dots form a heap from 16 to 40. "
       "(b) The heap alone, with three thin vertical lines at 26.21, 27 and 27.75. The tallest column, seven dots, is at 28.")


def dots(least):
    return [(v, 0.5 + j) for v, m in COUNTS.items() if v >= least for j in range(m)]


@figure("p7-mzes-newcomb", size=(FULL, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def newcomb(a, b):
    a.axes(-48, 43, 0, 8, xlabel="x", ylabel="", xticks=[-44, -20, -2, 20, 40], yticks=[], over=1.5, zero="",
           origin=(-48, 0))
    a.scatter(dots(-99), color="accent", r=0.95)
    a.caption = "all 66 values"
    b.axes(14.5, 41, 0, 9.4, xlabel="x", ylabel="", xticks=[16, 20, 24, 28, 32, 36, 40], yticks=[], over=0.6, zero="",
           origin=(14.5, 0))
    b.scatter(dots(0), color="accent", r=1.6)
    for x, top, lab, pos in ((MEAN, 7.6, "26.21", "above left"), (MEDIAN, 8.8, "27", "above"), (MEAN64, 7.6, "27.75", "above right")):
        b.segment((x, 0), (x, top), color="ink", width=0.7)
        b.label((x, top), lab, pos=pos, size="footnotesize", gap=1.2)
    b.caption = "the 64 values above 0"
