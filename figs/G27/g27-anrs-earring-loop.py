"""G27, Chapter 9, fig:anrs-earring-loop. The loop l_S for the odd numbers S on the Hawaiian earring.

Panel (a) shows I = [0, 1] cut into J_n = [1 - 2^(1-n), 1 - 2^(-n)] for n = 1, ..., 7 (the rest is too short to draw):
the loop runs once round C_n on J_n when n is odd and rests at 0 when n is even. Panel (b) shows C_1, ..., C_10 with the
odd ones dark. The program checks with exact fractions that J_n has length 2^(-n), that consecutive intervals share an
end point, and that the drawn intervals cover [0, 1 - 2^(-7)].
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

NJ = 7
J = [(1 - Fr(1, 2 ** (n - 1)), 1 - Fr(1, 2 ** n)) for n in range(1, NJ + 1)]
assert J[0] == (0, Fr(1, 2))
for n, (s, t) in enumerate(J, start=1):
    assert t - s == Fr(1, 2 ** n)
for (s0, t0), (s1, t1) in zip(J, J[1:]):
    assert t0 == s1
assert J[-1][1] == 1 - Fr(1, 2 ** NJ)
S = {n for n in range(1, 11) if n % 2 == 1}

ALT = ("Two panels. (a) A horizontal segment from 0 to 1, cut at 1/2, 3/4, 7/8 and so on into pieces J 1, J 2, J 3 "
       "and more, each half as long as the one before. The pieces J 1, J 3, J 5, J 7 are dark and the even ones are "
       "light. (b) Ten circles that touch at one point 0 and shrink, as in the Hawaiian earring. The first, third, "
       "fifth, seventh and ninth circles are dark, and the others are grey. The largest is labelled C 1.")


@figure("g27-anrs-earring-loop", size=(FULL * 0.9, 1.7), panels=2, share=False, alt=ALT)
def plot(a, b):
    for n, (s, t) in enumerate(J, start=1):
        dark = n in S
        a.segment((float(s), 0), (float(t), 0), color="accent" if dark else "light", width=3.0 if dark else 1.6)
        a.tick((float(s), 0), length=3)
        if n <= 3:
            a.label(((float(s) + float(t)) / 2, 0), f"J_{n}", pos="above", size="footnotesize", gap=4)
    a.segment((float(J[-1][1]), 0), (1, 0), color="light", width=1.0, dash="dotted")
    a.tick((1, 0), length=3)
    for x, txt in ((0, "0"), (0.5, r"\tfrac12"), (0.75, r"\tfrac34"), (1, "1")):
        a.label((x, 0), txt, pos="below", size="scriptsize", gap=4)
    a.view(-0.05, 1.05, -0.3, 0.3)
    for n in range(10, 0, -1):
        dark = n in S
        b.circle((1 / n, 0), 1 / n, color="accent" if dark else "muted", width=1.3 if dark else 0.6)
    b.label((1.0 + 1.0 / math.sqrt(2), 1 / math.sqrt(2)), "C_1", pos="above right", size="footnotesize")
    b.point((0, 0), "0", pos="left", size="footnotesize")
    b.view(-0.3, 2.3, -1.08, 1.08)
