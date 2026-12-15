"""S20, Chapter 1, fig:npt-kinds (05-npt-behaviour.md).

Four sequences for n = 1 to 8. (a) n^2 / 8 increases. (b) 8 / n decreases. (c) (-1)^n * 2 jumps between -2 and 2.
(d) 2 + (-1)^n * 2 / n goes up and down and settles near 2. The program asserts the direction of each step.
"""
from mhb.figlib import FULL, figure

N = range(1, 9)
seqs = [
    ([(n, n * n / 8) for n in N], "increasing"),
    ([(n, 8 / n) for n in N], "decreasing"),
    ([(n, 2 * (-1) ** n) for n in N], "neither"),
    ([(n, 2 + (-1) ** n * 2 / n) for n in N], "neither"),
]
inc = [b[1] > a[1] for a, b in zip(seqs[0][0], seqs[0][0][1:])]
dec = [b[1] < a[1] for a, b in zip(seqs[1][0], seqs[1][0][1:])]
assert all(inc) and all(dec)
for s, _ in seqs[2:]:
    steps = [b[1] > a[1] for a, b in zip(s, s[1:])]
    assert any(steps) and not all(steps)
assert abs(seqs[3][0][-1][1] - 2.25) < 1e-12


@figure("s20-npt-kinds", size=(FULL, 1.6), panels=4, share=True, aspect="auto", alt="Four small graphs of dots for n from 1 to 8. (a) Dots that rise from 0.125 to 8. (b) Dots that fall from 8 towards 1. (c) Dots that jump between -2 and 2. (d) Dots that go up and down around the height 2, closer and closer to it.")
def kinds(*cs):
    caps = ["$n^2/8$", "$8/n$", "$2(-1)^n$", "$2 + 2(-1)^n/n$"]
    for c, (pts, _), cap in zip(cs, seqs, caps):
        c.axes(0, 8.6, -2.6, 8.4, xlabel="", ylabel="", xticks=[2, 4, 6, 8], yticks=[-2, 2, 4, 6, 8], zero="")
        c.points(pts, color="accent", r=2.0)
        c.caption = cap
    cs[3].segment((0, 2), (8.6, 2), color="muted", dash="dashed")
