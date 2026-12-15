"""S20, Chapter 1, fig:npt-rises (03-npt-differences.md).

(a) The sequence 3n + 1: each step from a dot to the next rises by 3, the same each time. (b) The squares n^2:
the rises are 3, 5, 7, 9, 11, and they grow by 2 at each step. The rises are drawn as grey vertical bars.
"""
from mhb.figlib import FULL, figure

lin = [(n, 3 * n + 1) for n in range(1, 7)]
sq = [(n, n * n) for n in range(1, 7)]
rl = [b[1] - a[1] for a, b in zip(lin, lin[1:])]
rs = [b[1] - a[1] for a, b in zip(sq, sq[1:])]
assert rl == [3] * 5 and rs == [3, 5, 7, 9, 11]
assert sq[0] == (1, 1)


@figure("s20-npt-rises", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt="Two graphs of dots. Left: the dots of 3n + 1 for n from 1 to 6, at heights 4, 7, 10, 13, 16, 19; a grey bar under each step shows a rise of 3 each time. Right: the dots of n squared for n from 1 to 6, at heights 1, 4, 9, 16, 25, 36; the rises 3, 5, 7, 9, 11 are marked and grow by 2.")
def rises(a, b):
    for c, pts, rr, ymax, yt, name in ((a, lin, rl, 21, [5, 10, 15, 20], "3n + 1"), (b, sq, rs, 38, [10, 20, 30], "n^2")):
        c.axes(0, 6.6, 0, ymax, xlabel="n", ylabel="", xticks=list(range(1, 7)), yticks=yt)
        for (n, v), (m, w), r in zip(pts, pts[1:], rr):
            c.segment((m, v), (m, w), color="muted", width=2.2)
            c.segment((n, v), (m, v), color="muted", dash="dashed")
            c.label((m, (v + w) / 2), str(r), pos="right", size="scriptsize", color="muted")
        c.points(pts, color="accent", r=2.4)
        c.label((1.2, ymax * 0.9), name, pos="right", color="accent", size="footnotesize")
    a.caption = "equal rises"
    b.caption = "rises that grow by 2"
