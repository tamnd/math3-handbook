"""N3, Chapter 2, fig:mtop-linf-binary.

Two sequences s and t of 0s and 1s, with their first twelve terms drawn as dots at height 0 or 1. The ball
B(s, 1/2) of l-infinity holds the sequences whose terms lie in the open band of half width 1/2 about the terms of s,
drawn shaded, and the same for t. At a place where s and t differ the two bands only touch, so the balls are
disjoint.

The method: the program checks that d_inf(s, t) = 1 and that at each place k with s_k != t_k the open intervals
(s_k - 1/2, s_k + 1/2) and (t_k - 1/2, t_k + 1/2) are disjoint.
"""

from mhb.figlib import FULL, figure

S = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1]
T = [1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1]
assert max(abs(a - b) for a, b in zip(S, T)) == 1
D = [k for k in range(12) if S[k] != T[k]]
assert D and all(min(S[k], T[k]) + 0.5 <= max(S[k], T[k]) - 0.5 for k in D)
ALT = ("Twelve columns k = 1 to 12. In each column a filled dot marks the term s_k, 0 or 1, with a shaded bar from "
       "s_k - 1/2 to s_k + 1/2, and a ring marks t_k with a bar of a second colour. In most columns the two dots "
       "have the same height and the two bars stand side by side. In the columns 3, 6 and 10 one dot is at 0 and the "
       "other at 1, and the two bars meet only at height 1/2.")


@figure("n3-mtop-linf-binary", size=(FULL, 1.8), alt=ALT)
def binary(c):
    c.view(0.2, 12.9, -0.75, 1.75)
    for k in range(12):
        x = k + 1
        for v, col, dx in ((S[k], "series1", -0.13), (T[k], "series2", 0.13)):
            c.region([(x + dx - 0.11, v - 0.5), (x + dx + 0.11, v - 0.5), (x + dx + 0.11, v + 0.5),
                      (x + dx - 0.11, v + 0.5)], color=col, k=0.75)
        c.point((x - 0.13, S[k]), color="series1", r=1.5)
        c.point((x + 0.13, T[k]), color="series2", r=1.5, hollow=True)
        c.label((x, -0.5), str(x), pos="below", size="scriptsize", gap=2)
    c.line((0.4, 0.5), (12.7, 0.5), color="muted", dash="dotted")
    c.label((0.4, 0), "0", pos="left", size="footnotesize")
    c.label((0.4, 1), "1", pos="left", size="footnotesize")
    c.label((12.75, 1.45), "s", pos="left", color="series1")
    c.label((12.75, 1.1), "t", pos="left", color="series2")
