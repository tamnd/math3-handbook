"""S20, Chapter 2, fig:ari-signs (03-ari-graphs.md).

Three arithmetic sequences as dots, n = 1 to 6. (a) d = 2: 1, 3, 5, 7, 9, 11 go up. (b) d = 0: all terms are 4.
(c) d = -1.5: 10, 8.5, 7, 5.5, 4, 2.5 go down. The panels share one scale.
"""
from mhb.figlib import FULL, figure

seqs = [(1, 2), (4, 0), (10, -1.5)]
vals = [[a + (n - 1) * d for n in range(1, 7)] for a, d in seqs]
assert vals[0] == [1, 3, 5, 7, 9, 11] and vals[1] == [4] * 6 and vals[2] == [10, 8.5, 7, 5.5, 4, 2.5]


@figure("s20-ari-signs", size=(FULL, 1.9), panels=3, aspect="auto", alt="Three small graphs of dots for n from 1 to 6. Left, with d = 2, the dots rise from 1 to 11. Middle, with d = 0, the dots stay at 4. Right, with d = -1.5, the dots fall from 10 to 2.5.")
def signs(a, b, c):
    for cv, v, (a1, d) in zip((a, b, c), vals, seqs):
        cv.axes(0, 6.6, 0, 11.5, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[2, 4, 6, 8, 10])
        for n, y in enumerate(v, start=1):
            cv.point((n, y), color="accent", r=2.3)
        cv.caption = f"$d = {d:g}$"
