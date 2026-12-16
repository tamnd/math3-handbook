"""F3, Chapter 6, fig:crd-disjoint-union. The sum kappa + lambda as the size of a disjoint union.

Two sets may overlap, so the sum uses the copies A x {0} and B x {1}, which are disjoint. The program draws A with 3
points and B with 4 points that share one point, and their disjoint copies with 7 points in all.
"""

from mhb.figlib import FULL, figure, tint

A = ["a", "b", "c"]
B = ["c", "d", "e", "f"]
assert len(set(A) | set(B)) == 6 and len(A) + len(B) == 7

ALT = ("On the left, two overlapping ovals: A with the points a, b, c and B with the points c, d, e, f, so that c lies "
       "in both. On the right, two separate rows: A x {0} with the pairs (a, 0), (b, 0), (c, 0), and B x {1} with the "
       "pairs (c, 1), (d, 1), (e, 1), (f, 1). The union of the rows has 3 + 4 = 7 points, while the union of A and B "
       "has 6.")


@figure("f3-crd-disjoint-union", size=(FULL * 0.85, 1.7), alt=ALT)
def disjoint_union(c):
    c.rounded_rect(0, 0.0, 2.1, 1.1, 0.4, color="ink", width=0.6, fill=tint("accent", 0.92))
    c.rounded_rect(1.5, -0.6, 3.9, 0.5, 0.4, color="ink", width=0.6, fill=None)
    for i, s in enumerate(A[:2]):
        c.point((0.4 + 0.5 * i, 0.7), r=1.4)
        c.label((0.4 + 0.5 * i, 0.7), s, pos="above", size="footnotesize")
    c.point((1.8, 0.25), r=1.4)
    c.label((1.8, 0.25), "c", pos="above", size="footnotesize")
    for i, s in enumerate(B[1:]):
        c.point((2.5 + 0.45 * i, -0.2), r=1.4)
        c.label((2.5 + 0.45 * i, -0.2), s, pos="below", size="footnotesize")
    c.label((0.0, 1.1), "A", pos="above left", size="footnotesize")
    c.label((3.9, -0.6), "B", pos="below right", size="footnotesize")
    c.arrow((4.3, 0.25), (5.0, 0.25), width=0.5)
    for row, (pts, k) in enumerate([(A, 0), (B, 1)]):
        y = 0.8 - 1.0 * row
        for i, s in enumerate(pts):
            c.point((5.6 + 0.75 * i, y), r=1.4, color="accent" if row else "ink")
            c.label((5.6 + 0.75 * i, y), f"({s}, {k})", pos="above", size="scriptsize")
        c.label((5.3, y), rf"{'A' if k == 0 else 'B'} \times \{{{k}\}}", pos="left", size="footnotesize")
