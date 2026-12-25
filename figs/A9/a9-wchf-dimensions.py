"""A9, Chapter 12, fig:wchf-dimensions. The dimensions of the fundamental modules of the exceptional simple Lie algebras.

The program finds the positive roots by root strings and computes the dimensions with Weyl's formula and exact fractions. It
checks that the marked modules have the dimension rank plus number of roots.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def cartan(n, edges):
    c = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j, m in edges:                    # m edges, with alpha_i longer than alpha_j if m > 1
        c[i - 1][j - 1], c[j - 1][i - 1] = -m, -1
    return c


def positive(c):
    n = len(c)
    level = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    roots = set(level)
    while level:
        new = set()
        for b in level:
            for i in range(n):
                r, low = 0, list(b)
                while True:
                    low[i] -= 1
                    if tuple(low) not in roots:
                        break
                    r += 1
                if (sum(b) > 1 or b[i] == 0) and r - sum(b[j] * c[j][i] for j in range(n)) >= 1:
                    new.add(tuple(x + (k == i) for k, x in enumerate(b)))
        roots |= new
        level = sorted(new)
    return roots


def dims(c, d):
    pos = positive(c)
    out = []
    for i in range(len(c)):
        v = F(1)
        for a in pos:
            low = sum(x * y for x, y in zip(a, d))
            v *= F(low + a[i] * d[i], low)
        assert v.denominator == 1
        out.append(int(v))
    return out, len(c) + 2 * len(pos)


def chain(*v):
    return [(i, j, 1) for i, j in zip(v, v[1:])]


ALGEBRAS = [("G_2", cartan(2, [(2, 1, 3)]), (1, 3), 2), ("F_4", cartan(4, [(1, 2, 1), (2, 3, 2), (3, 4, 1)]), (2, 2, 1, 1), 1)]
ALGEBRAS += [(f"E_{n}", cartan(n, chain(1, *range(3, n + 1)) + [(2, 4, 1)]), (1,) * n, a) for n, a in ((6, 2), (7, 1), (8, 8))]
DIMS = {}
for name, c0, d0, adj in ALGEBRAS:
    DIMS[name], total = dims(c0, d0)
    assert DIMS[name][adj - 1] == total
assert DIMS["G_2"] == [7, 14] and DIMS["F_4"] == [52, 1274, 273, 26] and DIMS["E_6"] == [27, 78, 351, 2925, 351, 27]
assert DIMS["E_7"] == [133, 912, 8645, 365750, 27664, 1539, 56]
assert DIMS["E_8"] == [3875, 147250, 6696000, 6899079264, 146325270, 2450240, 30380, 248]
ALT = ("Five Dynkin diagrams with a dimension at each vertex. G_2: 7, 14. F_4: 52, 1274, 273, 26. E_6: 27, 78, 351, 2925, 351, "
       "27. E_7: 133, 912, 8645, 365750, 27664, 1539, 56. E_8: 3875, 147250, 6696000, 6899079264, 146325270, 2450240, 30380, "
       "248. The vertices with 14, 52, 78, 133 and 248 are filled with color. In E_6, E_7 and E_8 vertex 2 is above vertex 4.")
DX = 1.02


@figure("a9-wchf-dimensions", size=(FULL, 3.6), alt=ALT)
def dimensions(c):
    rows = {"G_2": (0.0, 0.0), "F_4": (3 * DX, 0.0), "E_6": (0.0, -1.55), "E_7": (0.0, -3.1), "E_8": (0.0, -4.65)}
    for name, c0, _, adj in ALGEBRAS:
        ox, oy = rows[name]
        n = len(c0)
        line = list(range(1, n + 1)) if name[0] != "E" else [1] + list(range(3, n + 1))
        pos = {v: (ox + k * DX, oy) for k, v in enumerate(line)}
        if name[0] == "E":
            pos[2] = (ox + 2 * DX, oy + 0.72)
        c.label((-0.75 if ox == 0 else ox - 0.6, oy), name, pos="center", size="small")
        for i in range(n):
            for j in range(i + 1, n):
                m = c0[i][j] * c0[j][i]
                if not m:
                    continue
                (x, y), (u, v) = pos[i + 1], pos[j + 1]
                for t in {1: (0,), 2: (-0.035, 0.035), 3: (-0.055, 0, 0.055)}[m]:
                    c.segment((x, y + t), (u, v + t), width=0.9)
                if m > 1:                        # the arrow points to the shorter root
                    s = 0.09 if abs(c0[i][j]) > 1 else -0.09
                    mid = (x + u) / 2
                    c.polyline([(mid - s, y + 0.13), (mid + s, y), (mid - s, y - 0.13)], width=1.0)
        for v, p in pos.items():
            c.circle(p, 0.075, fill="accent" if v == adj else "white", color="accent" if v == adj else "ink", width=1.0)
            up = name[0] == "E" and v == 2
            c.label(p, str(DIMS[name][v - 1]), pos="right" if up else "below", size="footnotesize", gap=7,
                    color="accent" if v == adj else "ink")
            c.label(p, str(v), pos="left" if up else "above right" if name[0] == "E" and v == 4 else "above", size="scriptsize",
                    gap=6, color="muted")
