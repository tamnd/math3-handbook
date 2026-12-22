"""A10, Chapter 13, fig:tdrf-opening. Two algebras and their indecomposable modules.

The program lists the intervals [i, j] of the row 3 -> 2 -> 1 and finds those on which the composite of the two arrows
is 0.
"""

from mhb.figlib import FULL, figure

MODULES = [(1, 1), (2, 2), (3, 3), (1, 2), (2, 3), (1, 3)]
assert sorted(MODULES) == [(i, j) for i in (1, 2, 3) for j in range(i, 4)]
LEFT = [m for m in MODULES if not (m[0] == 1 and m[1] == 3)]          # the composite is 1 only on [1, 3]
assert len(LEFT) == 5

ALT = ("Two panels. At the top of each one is the row of vertices 3, 2, 1 with two arrows to the right. On the right "
       "an arc from 3 to 1 has the label 0. Below are the modules, drawn as three places with filled dots at the "
       "vertices of the module and arrows between neighbors. The left panel has the six modules [1,1], [2,2], [3,3], "
       "[1,2], [2,3] and [1,3]. In the right panel the place of [1,3] is an empty dashed frame.")
D = 0.62                                                              # the distance of two vertices


def module(c, x, y, m, lost):
    c.label((x - 0.3, y), f"[{m[0]},{m[1]}]", pos="left", size="small", color="muted" if lost else "ink")
    if lost:
        c.rounded_rect(x - 0.18, y - 0.2, x + 2 * D + 0.18, y + 0.2, 0.12, color="muted", dash="dashed", width=0.7)
        return
    for v in (3, 2, 1):
        p = (x + (3 - v) * D, y)
        if m[0] <= v <= m[1]:
            c.point(p, color="accent", r=2.1)
            if v > m[0]:
                c.arrow((p[0] + 0.13, y), (p[0] + D - 0.13, y), color="accent", width=0.9)
        else:
            c.point(p, color="light", r=1.4)


@figure("a10-tdrf-opening", size=(0.95 * FULL, 1.75), alt=ALT)
def opening(c):
    for k, x in enumerate((0, 7.0)):
        for v in (3, 2, 1):
            c.label((x + 0.75 + (3 - v) * 1.1, 1.35), str(v), pos="center")
        for v in (3, 2):
            a = x + 0.75 + (3 - v) * 1.1
            c.arrow((a + 0.22, 1.35), (a + 0.88, 1.35), width=1.0)
        if k:
            pts = [(x + 0.8 + 2.1 * t / 20, 1.62 + 0.4 * (1 - (t / 10 - 1) ** 2)) for t in range(21)]
            c.path(pts, color="muted", dash="dashed", width=0.8, arrow="->")
            c.label((x + 1.85, 2.02), "0", pos="above", color="muted", size="small")
        for n, m in enumerate(MODULES):
            module(c, x + 2.75 * (n // 3), 0.45 - 0.62 * (n % 3), m, k == 1 and m not in LEFT)
    c.segment((5.25, -1.0), (5.25, 1.9), color="light", width=0.6)
