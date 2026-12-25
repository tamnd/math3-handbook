"""A10, Chapter 6, fig:grco-cocycle. The two halves of the boundary of a tetrahedron with the edges g, h, k.

The program checks the identity for the factor sets of a section of Z -> Z/n, the carries, and that the two pairs of
triangles have the same boundary.
"""

from collections import Counter

from mhb.figlib import FULL, figure

for n in (2, 3, 10):
    f = lambda i, j: (i % n + j % n) // n
    assert all(f(g, h) + f(g + h, k) == f(h, k) + f(g, h + k) for g in range(n) for h in range(n) for k in range(n))


def boundary(*triangles):
    total = Counter()
    for a, b, c in triangles:
        total[b, c] += 1
        total[a, c] -= 1
        total[a, b] += 1
    return {e: v for e, v in total.items() if v}


assert boundary((0, 1, 2), (0, 2, 3)) == boundary((1, 2, 3), (0, 1, 3)) == {(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 3): -1}

ALT = ("Two copies of a quadrilateral with the corners 1, g, g h, g h k. Three sides are arrows g, h, k, and the fourth "
       "side is the arrow g h k from the first corner to the last. Left: the diagonal g h divides it into a triangle "
       "with f of g and h and a triangle with f of g h and k. Right: the diagonal h k divides it into a triangle with "
       "g times f of h and k and a triangle with f of g and h k. An equality sign is between them.")

P = [(0.0, 0.0), (0.55, 2.5), (3.7, 2.8), (4.6, 0.25)]


def arrow(c, p, q, name, pos, color="ink"):
    f = 0.1 / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    c.arrow((p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])), (q[0] - f * (q[0] - p[0]), q[1] - f * (q[1] - p[1])),
            color=color, width=0.9)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), name, pos=pos, color=color, size="footnotesize")


@figure("a10-grco-cocycle", size=(FULL, 2.2), alt=ALT)
def cocycle(c):
    mean = lambda *t: (sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3)
    for ox, diag, parts in ((0.0, (0, 2), (((0, 1, 2), "f(g, h)", 0.85), ((0, 2, 3), "f(gh, k)", 0.93))),
                            (6.6, (1, 3), (((1, 2, 3), "g f(h, k)", 0.85), ((0, 1, 3), "f(g, hk)", 0.93)))):
        q = [(x + ox, y) for x, y in P]
        for tri, text, k in parts:
            pts = [q[i] for i in tri]
            c.region(pts, k=k)
            c.label(mean(*pts), text, pos="center")
        arrow(c, q[0], q[1], "g", "left")
        arrow(c, q[1], q[2], "h", "above")
        arrow(c, q[2], q[3], "k", "right")
        arrow(c, q[0], q[3], "ghk", "below")
        a, b = diag
        x, y = q[a][0] + 0.7 * (q[b][0] - q[a][0]), q[a][1] + 0.7 * (q[b][1] - q[a][1])
        arrow(c, q[a], q[b], "", "above", color="accent")
        c.label((x, y), "gh" if a == 0 else "hk", pos="above left" if a == 0 else "above right", color="accent",
                size="footnotesize")
        for p, name, pos in zip(q, ("1", "g", "gh", "ghk"), ("below left", "above left", "above right", "below right")):
            c.point(p, name, pos=pos, r=2.2, size="footnotesize")
    c.label((5.55, 1.4), "=", pos="center")
