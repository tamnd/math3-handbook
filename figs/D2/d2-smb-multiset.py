"""D2, Chapter 7, fig:smb-multiset. A multiset of rooted trees of size 10, grouped by kind.

The kinds are the single vertex (size 1) three times, the path of two vertices (size 2) twice, and the root with two
leaves (size 3) once. The method: the program checks that the sizes add to 3 * 1 + 2 * 2 + 1 * 3 = 10, and that the
term x^10 arises from the factors 1/(1 - x), 1/(1 - x^2) and 1/(1 - x^3) as x^3 * x^4 * x^3. Each kind has its own
colour, with the multiplicity m under the group.
"""

from mhb.figlib import FULL, figure, style

KINDS = [
    ("series1", 1, 3, [(0.0, 0.0)], []),
    ("series2", 2, 2, [(0.0, 0.0), (0.0, -0.6)], [(0, 1)]),
    ("series3", 3, 1, [(0.0, 0.0), (-0.3, -0.6), (0.3, -0.6)], [(0, 1), (0, 2)]),
]
assert sum(size * m for _, size, m, _, _ in KINDS) == 10
assert all(len(pts) == size for _, size, _, pts, _ in KINDS)
assert [size * m for _, size, m, _, _ in KINDS] == [3, 4, 3]

ALT = ("Three groups of trees drawn with the root at the top. The first group is three single vertices, with m = 3 "
       "under it. The second is two paths of two vertices, with m = 2. The third is one root with two leaves, with "
       "m = 1. Each group has its own colour, and the sizes add up to 10.")


@figure("d2-smb-multiset", size=(FULL * 0.85, 1.25), alt=ALT)
def multiset(c):
    x = 0.0
    for col, size, m, pts, edges in KINDS:
        start = x
        for k in range(m):
            for i, j in edges:
                a, b = pts[i], pts[j]
                c.segment((x + a[0], a[1]), (x + b[0], b[1]), color=col, width=style.CURVE)
            for p in pts:
                c.point((x + p[0], p[1]), color=col, r=2.2)
            x += 0.6 if size < 3 else 0.9
        mid = (start + x - (0.6 if size < 3 else 0.9)) / 2
        c.label((mid, -1.0), f"m = {m}", pos="center", size="footnotesize", color=col)
        c.label((mid, 0.45), rf"\lvert \beta \rvert = {size}", pos="center", size="scriptsize", color="muted")
        x += 0.9
