"""S21, Chapter 6, fig:inx-two (02-inx-two.md).

A class of 30: 18 play football (F), 15 play chess (C), 7 play both. The regions hold 18 - 7 = 11, 7, 15 - 7 = 8,
and 30 - (18 + 15 - 7) = 4 pupils.
"""
from mhb.figlib import FULL, figure, tint

N, F, C, BOTH = 30, 18, 15, 7
ONLY_F, ONLY_C = F - BOTH, C - BOTH
UNION = F + C - BOTH
assert (ONLY_F, BOTH, ONLY_C, N - UNION) == (11, 7, 8, 4) and ONLY_F + BOTH + ONLY_C + N - UNION == N


@figure("s21-inx-two", size=(FULL * 0.7, 2.0), alt="A rectangle for the class of 30 pupils with two overlapping discs, F for football and C for chess. The part of F outside C holds 11, the overlap holds 7, the part of C outside F holds 8, and the part of the rectangle outside both discs holds 4.")
def two(c):
    c.polygon([(0, 0), (6, 0), (6, 3), (0, 3)], color="ink")
    for x in (2.3, 3.7):
        c.circle((x, 1.5), 1.15, color=None, fill=tint("accent", 0.5), opacity=0.45, layer=0)
        c.circle((x, 1.5), 1.15, color="ink")
    c.label((1.75, 1.5), str(ONLY_F), pos="center")
    c.label((3.0, 1.5), str(BOTH), pos="center")
    c.label((4.25, 1.5), str(ONLY_C), pos="center")
    c.label((5.5, 0.35), str(N - UNION), pos="center")
    c.label((1.2, 2.6), "F", pos="center")
    c.label((4.8, 2.6), "C", pos="center")
    c.label((0.1, 2.9), "U", pos="below right")
