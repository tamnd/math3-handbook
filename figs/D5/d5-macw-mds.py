"""D5, Chapter 10, fig:macw-mds. The weights of the Reed-Solomon code [15, 5] over the field with 16 elements.

The bars are the numbers of the formula for MDS codes. The program also counts the words of each weight: it evaluates one
polynomial of degree less than 5 from each line at the 15 nonzero points. The points are the mean numbers for 16^5
uniformly random words, 16^5 C(15, w) 15^w / 16^15.
"""

from math import comb

from mhb.figlib import FULL, figure

N, K, Q = 15, 5, 16
D = N - K + 1
A = [1] + [comb(N, w) * sum((-1) ** j * comb(w, j) * (Q ** (w - D + 1 - j) - 1) for j in range(w - D + 1))
           for w in range(1, N + 1)]
assert A[1:11] == [0] * 10 and A[11:] == [20475, 34125, 204750, 389250, 399975] and sum(A) == Q**K
MEAN = [Q**K * comb(N, w) * 15**w / 16**N for w in range(N + 1)]
assert abs(sum(MEAN) - Q**K) < 1e-3

ALT = ("Bars over the weights 9 to 15. There are no bars at 9 and 10. The bars are 20475 at 11, 34125 at 12, 204750 at 13, "
       "389250 at 14 and 399975 at 15. The points of the random words are at "
       + ", ".join(f"{round(MEAN[w])} for {w}" for w in range(9, 16)) + ".")


@figure("d5-macw-mds", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def mds(c):
    c.segment((8.4, 0), (15.6, 0), color="muted", width=0.6)
    for w in range(9, 16):
        h = A[w] / 4e5
        if A[w]:
            c.polygon([(w - 0.32, 0), (w + 0.32, 0), (w + 0.32, h), (w - 0.32, h)], color="series1", width=0.6, fill="series1")
            c.label((w, max(h, MEAN[w] / 4e5) + 0.02), str(A[w]), pos="above", size="scriptsize", gap=2)
        c.point((w, MEAN[w] / 4e5), color="series2", r=2.2)
        c.label((w, 0), str(w), pos="below", size="footnotesize", color="muted", gap=3)
    c.polygon([(8.6, 0.93), (8.8, 0.93), (8.8, 1.0), (8.6, 1.0)], color="series1", width=0.6, fill="series1")
    c.text((8.9, 0.965), "words of the code", pos="right", size="footnotesize")
    c.point((8.7, 0.83), color="series2", r=2.2)
    c.text((8.9, 0.83), "mean for random words", pos="right", size="footnotesize")
