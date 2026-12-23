"""D7, Chapter 8, fig:ldim-ramsey. The sizes of an intersection of two 8-subsets of [27], and which of them make an edge.

The method: the size j makes an edge when j + 1 is divisible by 3. The program checks the numbers of the caption.
"""

from math import comb

from mhb.figlib import FULL, figure

P = 3
K = P * P - 1
EDGE = [j for j in range(K) if (j + 1) % P == 0]
REST = [j for j in range(K) if j not in EDGE]
assert EDGE == [2, 5] and len(REST) == 6 and {j % P for j in REST} == {0, 1} and (K + 1) % P == 0
assert comb(P ** 3, P - 1) == 351 and comb(P ** 3, K) == 2220075
ALT = ("A scale with the numbers 0 to 8. The numbers 2 and 5 have large filled points above the line. The numbers 0, 1, 3, 4, "
       "6 and 7 have hollow points. The number 8 has a small square. Below the numbers are the classes 0, 1, 2 "
       "modulo 3.")


@figure("d7-ldim-ramsey", size=(FULL, 1.15), aspect="equal", alt=ALT)
def ramsey(c):
    c.segment((-0.4, 0), (8.4, 0), color="muted", width=0.8)
    for j in range(K + 1):
        if j == K:
            s = 0.13
            c.polygon([(j - s, -s), (j + s, -s), (j + s, s), (j - s, s)], fill="ink", color="ink", width=0.6)
        else:
            c.point((j, 0), r=3.6 if j in EDGE else 2.8, color="accent" if j in EDGE else "ink", hollow=j not in EDGE)
        c.label((j, 0.45), str(j), pos="center", size="footnotesize", color="accent" if j in EDGE else "ink")
        c.label((j, -0.45), str(j % P), pos="center", size="footnotesize", color="muted")
    c.label((-1.15, 0.45), r"\lvert A \cap B \rvert", pos="center", size="footnotesize")
    c.label((-1.15, -0.45), r"\mathrm{mod}\ 3", pos="center", size="footnotesize", color="muted")
