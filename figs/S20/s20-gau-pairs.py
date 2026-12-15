"""S20, Chapter 3, fig:gau-pairs (01-gau-story.md).

(a) The numbers 1 to 10 joined in 5 pairs k, 11 - k by flat arcs, each with the sum 11. (b) The numbers 1 to 9 in
4 pairs k, 10 - k with the sum 10, and the middle number 5 ringed: it has no partner.
"""
import math

from mhb.figlib import FULL, figure


def pairs(n):
    return [(k, n + 1 - k) for k in range(1, n // 2 + 1)]


A, B = pairs(10), pairs(9)
assert len(A) == 5 and all(p + q == 11 for p, q in A) and sum(p + q for p, q in A) == 55
assert len(B) == 4 and all(p + q == 10 for p, q in B) and sum(p + q for p, q in B) + 5 == 45 == sum(range(1, 10))


def draw(c, n, ps, total):
    cx = (n + 1) / 2
    for k in range(1, n + 1):
        c.label((k, 0), str(k), pos="center", size="small")
    for p, q in ps:
        r = (q - p) / 2
        pts = [(cx + r * math.cos(math.pi * i / 40), 0.35 + 0.45 * r * math.sin(math.pi * i / 40)) for i in range(41)]
        c.path(pts, color="accent")
    p, q = ps[0]
    c.label((cx, 0.35 + 0.45 * (q - p) / 2), str(p + q), pos="above", size="footnotesize", color="accent", gap=1.0)
    c.label((cx, -0.85), total, pos="center", size="small")


@figure("s20-gau-pairs", size=(FULL, 1.7), panels=2, alt="Left: the numbers 1 to 10 in a row with five nested arcs joining 1 and 10, 2 and 9, 3 and 8, 4 and 7, 5 and 6; the sum is 5 times 11, which is 55. Right: the numbers 1 to 9 with four arcs joining 1 and 9, 2 and 8, 3 and 7, 4 and 6, and a ring round the middle number 5; the sum is 4 times 10 plus 5, which is 45.")
def fig(a, b):
    draw(a, 10, A, "$5 \\cdot 11 = 55$")
    draw(b, 9, B, "$4 \\cdot 10 + 5 = 45$")
    b.circle((5, 0), 0.38, color="ink")
