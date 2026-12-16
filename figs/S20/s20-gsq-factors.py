"""S20, Chapter 4, fig:gsq-factors (01-gsq-same-factor.md).

Two sequences with a fixed factor, as bars. (a) 3, 6, 12, 24, 48 with arrows "times 2". (b) 81, 27, 9, 3, 1 with
arrows "times 1/3". The bar heights are the terms, scaled so that the largest bar is 2.2 units high.
"""
from mhb.figlib import FULL, figure

A = [3 * 2 ** k for k in range(5)]
B = [81 // 3 ** k for k in range(5)]
assert A == [3, 6, 12, 24, 48] and B == [81, 27, 9, 3, 1]
assert all(b == 2 * a for a, b in zip(A, A[1:])) and all(3 * b == a for a, b in zip(B, B[1:]))


def bars(c, seq, factor):
    s = 2.2 / max(seq)
    for i, v in enumerate(seq):
        c.region([(i - 0.28, 0), (i + 0.28, 0), (i + 0.28, v * s), (i - 0.28, v * s)], color="accent", k=0.55,
                 edge="accent")
        c.label((i, v * s), str(v), pos="above", size="footnotesize")
    for i in range(len(seq) - 1):
        c.arrow((i + 0.15, -0.3), (i + 0.85, -0.3), color="ink")
        c.label((i + 0.5, -0.3), factor, pos="below", size="scriptsize")
    c.path([(-0.5, 0), (len(seq) - 0.5, 0)], color="ink", width=0.5)


@figure("s20-gsq-factors", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Two bar charts. The first has bars 3, 6, 12, 24 and 48 that double from left to right, with arrows marked times 2 under them. The second has bars 81, 27, 9, 3 and 1 that shrink, with arrows marked times one third.")
def factors(a, b):
    bars(a, A, "\\times 2")
    bars(b, B, "\\times \\tfrac13")
    a.caption = "$r = 2$"
    b.caption = "$r = \\frac13$"
