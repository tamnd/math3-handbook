"""T1, Chapter 3, fig:qres-gauss-lemma. Gauss's lemma for p = 13 and a = 5.

The multiples 5, 10, 15, 20, 25, 30 of 5, reduced modulo 13, are 5, 10, 2, 7, 12, 4. They are marked on the line from
0 to 13. Those above 13/2, namely 10, 7 and 12, are orange. There are three of them, so (5/13) = (-1)^3 = -1. The
program checks the count against Euler's criterion.
"""

from mhb.figlib import FULL, figure

P, A = 13, 5
H = (P - 1) // 2
M = [k * A % P for k in range(1, H + 1)]
BIG = [m for m in M if m > P / 2]
assert M == [5, 10, 2, 7, 12, 4] and BIG == [10, 7, 12]
assert pow(A, H, P) == P - 1 and (-1) ** len(BIG) == -1

ALT = ("A number line from 0 to 13 with a dashed mark at 6.5. Six points carry the labels 1 times 5, 2 times 5 and so "
       "on up to 6 times 5. They sit at 5, 10, 2, 7, 12 and 4. The three points 10, 7 and 12 to the right of 6.5 are "
       "orange; the three points 2, 4 and 5 to the left are blue.")


@figure("t1-qres-gauss-lemma", size=(FULL, 1.3), alt=ALT)
def line(c):
    s = 0.42
    c.segment((0, 0), (P * s, 0), color="ink", width=0.5)
    for v in range(P + 1):
        c.tick((v * s, 0))
        c.label((v * s, -0.05), str(v), pos="below", size="scriptsize", color="muted")
    c.segment((P / 2 * s, -0.25), (P / 2 * s, 0.55), color="muted", width=0.5, dash="dashed")
    c.label((P / 2 * s, 0.55), r"p/2", pos="above", size="scriptsize", color="muted")
    for k, m in enumerate(M, start=1):
        col = "series2" if m in BIG else "series1"
        c.point((m * s, 0), color=col, r=2.2)
        c.label((m * s, 0.12), rf"{k} \cdot 5", pos="above", size="scriptsize", color=col)
