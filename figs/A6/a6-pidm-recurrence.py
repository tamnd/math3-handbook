"""A6, Chapter 4, fig:pidm-recurrence. The terms of a_{n+2} = 4 a_{n+1} - 4 a_n divided by 2^n.

The program runs the recurrence from the starts (1, 4) and (0, 2) for n = 0, ..., 8, checks a_n = (1 + n) 2^n and
a_n = n 2^n exactly, and checks the first terms 1, 4, 12, 32, 80 of the caption's example.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure


def run(a0, a1, n=9):
    a = [a0, a1]
    while len(a) < n:
        a.append(4 * a[-1] - 4 * a[-2])
    return a


A = run(1, 4)
B = run(0, 2)
assert A[:5] == [1, 4, 12, 32, 80]
assert all(A[n] == (1 + n) * 2 ** n and B[n] == n * 2 ** n for n in range(9))
QA = [Fraction(A[n], 2 ** n) for n in range(9)]
QB = [Fraction(B[n], 2 ** n) for n in range(9)]
assert QA == list(range(1, 10)) and QB == list(range(9))

ALT = ("Axes with n from 0 to 8 across and a_n over 2^n up. Two rows of dots: for the start (1, 4) the dots are at "
       "heights 1, 2, ..., 9, on the line 1 + n; for the start (0, 2) they are at heights 0, 1, ..., 8, on the line "
       "n. Each set of dots lies on a dashed line.")


@figure("a6-pidm-recurrence", size=(FULL * 0.7, 2.4), alt=ALT)
def recurrence(c):
    c.axes(0, 8.5, 0, 9.5, xlabel="n", ylabel=r"a_n / 2^n", xticks=list(range(0, 9, 2)), yticks=[0, 3, 6, 9])
    c.path([(0, 1), (8.4, 9.4)], color="series1", dash="dashed", width=0.6)
    c.path([(0, 0), (8.4, 8.4)], color="series2", dash="dashed", width=0.6)
    for n in range(9):
        c.point((n, float(QA[n])), color="series1", r=1.8)
        c.point((n, float(QB[n])), color="series2", r=1.8)
    c.label((8.4, 9.4), "1 + n", pos="right", size="scriptsize", color="series1")
    c.label((8.4, 8.4), "n", pos="right", size="scriptsize", color="series2")
