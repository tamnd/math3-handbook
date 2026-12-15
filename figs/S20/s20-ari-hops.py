"""S20, Chapter 2, fig:ari-hops (01-ari-same-step.md).

Two sequences as hops on a number line. (a) 3, 7, 11, 15, 19: every hop is +4. (b) 1, 4, 9, 16: the hops are
+3, +5, +7, so they are not equal. Each hop is drawn as an arc over the line.
"""
from mhb.figlib import FULL, figure

A = [3 + 4 * k for k in range(5)]
B = [k * k for k in range(1, 5)]
assert A == [3, 7, 11, 15, 19] and B == [1, 4, 9, 16]
assert len({b - a for a, b in zip(A, A[1:])}) == 1
assert [b - a for a, b in zip(B, B[1:])] == [3, 5, 7]


def hop(c, x0, x1, text, color):
    h = 0.35 + 0.08 * (x1 - x0)
    pts = [(x0 + t / 20 * (x1 - x0), 0.12 + h * 4 * (t / 20) * (1 - t / 20)) for t in range(21)]
    c.path(pts, color=color, arrow="->")
    c.label(((x0 + x1) / 2, 0.12 + h), text, pos="above", size="scriptsize", color=color)


@figure("s20-ari-hops", size=(FULL, 2.0), panels=2, cols=1, alt="Two number lines from 0 to 20. On the upper line, dots at 3, 7, 11, 15 and 19 with four equal arcs, each marked plus 4. On the lower line, dots at 1, 4, 9 and 16 with arcs marked plus 3, plus 5 and plus 7, which grow.")
def hops(a, b):
    for c, seq, col in ((a, A, "accent"), (b, B, "ink")):
        c.number_line(0, 20, 1, every=1, size="scriptsize")
        for x0, x1 in zip(seq, seq[1:]):
            hop(c, x0, x1, f"+{x1 - x0}", col)
        for x in seq:
            c.point((x, 0), color=col, r=2.2)
    a.caption = "the same step"
    b.caption = "steps that change"
