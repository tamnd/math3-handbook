"""D2, Chapter 7, fig:smb-alkanes. The three alkanes C5H12 as trees of carbon atoms.

The carbon atoms sit on the square grid with their bonds along the axes. The method: for each tree the program
checks that it has 5 vertices and 4 edges, that each carbon atom has at most 4 bonds, and puts a hydrogen atom on each
of the 4 grid directions that the tree leaves free, which gives 4 * 5 - 2 * 4 = 12 hydrogen atoms. It also checks that
the three trees are the three free trees with 5 vertices, by their degree sequences.
"""

from mhb.figlib import FULL, figure, style

MOLS = [
    ("pentane", [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)], [(0, 1), (1, 2), (2, 3), (3, 4)]),
    ("isopentane", [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1)], [(0, 1), (1, 2), (2, 3), (1, 4)]),
    ("neopentane", [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)], [(0, 1), (0, 2), (0, 3), (0, 4)]),
]
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
HYD = []
for name, pts, edges in MOLS:
    assert len(pts) == 5 and len(edges) == 4
    used = {i: set() for i in range(5)}
    for a, b in edges:
        d = (pts[b][0] - pts[a][0], pts[b][1] - pts[a][1])
        assert d in DIRS
        used[a].add(d)
        used[b].add((-d[0], -d[1]))
    free = [(i, d) for i in range(5) for d in DIRS if d not in used[i]]
    assert len(free) == 12
    HYD.append(free)
DEGS = [sorted(sum(1 for e in edges if i in e) for i in range(5)) for _, _, edges in MOLS]
assert DEGS == [[1, 1, 2, 2, 2], [1, 1, 1, 2, 3], [1, 1, 1, 1, 4]]

ALT = ("Three molecules side by side. Pentane is a row of five carbon atoms. Isopentane is a row of four with a fifth "
       "atom above the second. Neopentane is a centre atom with four neighbours in a cross. The carbon atoms are "
       "coloured dots joined by bonds, and each free bond ends in a small grey dot for a hydrogen atom, twelve in "
       "each molecule.")


@figure("d2-smb-alkanes", size=(FULL * 0.9, 1.5), alt=ALT)
def alkanes(c):
    offsets = [0.0, 6.6, 12.8]
    for (name, pts, edges), free, ox in zip(MOLS, HYD, offsets):
        P = [(ox + x, y) for x, y in pts]
        for i, d in free:
            q = (P[i][0] + 0.45 * d[0], P[i][1] + 0.45 * d[1])
            c.segment(P[i], q, color="muted", width=style.CTRL)
            c.point(q, color="muted", r=1.2)
        for a, b in edges:
            c.segment(P[a], P[b], color="ink", width=style.CURVE)
        for p in P:
            c.point(p, color="series1", r=2.6)
        cx = sum(p[0] for p in P) / 5
        c.text((cx, -1.95), name, size="footnotesize")
