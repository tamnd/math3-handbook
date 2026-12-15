"""S20, Chapter 5, fig:gsm-sums (01-gsm-formula.md).

Two panels of bars for n = 1 to 6. (a) The sums of 1, 2, 4, ...: S_n = 2^n - 1 = 1, 3, 7, 15, 31, 63, which grow
faster and faster. (b) The sums of 1, 1/2, 1/4, ...: S_n = 2 - 1/2^(n-1) = 1, 1.5, ..., 1.96875, which stay below
the dashed line at 2. Each sum is computed by adding the terms and checked against the formula.
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure

a = [sum(2 ** k for k in range(n)) for n in range(1, 7)]
b = [sum(Q(1, 2 ** k) for k in range(n)) for n in range(1, 7)]
assert a == [2 ** n - 1 for n in range(1, 7)] == [1, 3, 7, 15, 31, 63]
assert b == [2 - Q(1, 2 ** (n - 1)) for n in range(1, 7)] and b[-1] == Q(63, 32) and all(x < 2 for x in b)


@figure("s20-gsm-sums", size=(FULL * 0.9, 2.2), panels=2, share=False, aspect="auto", alt="Two bar charts with n from 1 to 6. Left, ratio 2: the bars have heights 1, 3, 7, 15, 31 and 63, and each one is about twice the one before. Right, ratio one half: the bars have heights 1, 1.5, 1.75, 1.875, 1.94 and 1.97; they come closer and closer to a dashed line at 2 but stay below it.")
def sums(c1, c2):
    for c, vals, top, ticks, tl, title in (
            (c1, a, 66, [10, 20, 30, 40, 50, 60], None, r"r = 2"),
            (c2, [float(x) for x in b], 2.2, [0.5, 1, 1.5, 2], ["0.5", "1", "1.5", "2"], r"r = \tfrac12")):
        c.axes(0, 6.6, 0, top, xlabel="n", ylabel="S_n", xticks=[1, 2, 3, 4, 5, 6], yticks=ticks, yticklabels=tl)
        for n, v in enumerate(vals, start=1):
            c.region([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, v), (n - 0.3, v)], color="accent", k=0.55, edge="ink",
                     width=0.5)
        c.label((3.5, top * 1.12), title, pos="center", size="small")
    c2.path([(0, 2), (6.6, 2)], color="muted", dash="dashed", width=0.8)
    for n, v in enumerate(a, start=1):
        c1.label((n, v), str(v), pos="above", size="scriptsize")
