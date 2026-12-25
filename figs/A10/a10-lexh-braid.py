"""A10, Chapter 2, fig:lexh-braid. The braid of the four long exact sequences of A -> B -> C.

The groups of one period stand in four columns, so every arrow goes to the right. The program follows the four
sequences through the grid and checks that each group lies on exactly two of them.
"""

from collections import Counter

from mhb.figlib import FULL, figure

COL = {"A": 0, "B": 1, "C": 2, "B/A": 2, "C/A": 3, "C/B": 4}
SEQ = {"AB": ("A", "B", "B/A"), "AC": ("A", "C", "C/A"), "BC": ("B", "C", "C/B"), "Q": ("B/A", "C/A", "C/B")}
STYLE = {"AB": ("ink", "solid"), "AC": ("ink", "dashed"), "BC": ("accent", "solid"), "Q": ("accent", "dashed")}
assert Counter(g for s in SEQ.values() for g in s) == {g: 2 for g in COL}


def place(g, n):
    """Column and row (1, 0, -1) of the group of g in degree i + n. The two rows change places in each period."""
    col = COL[g] + 4 * n
    row = {"A": 1, "B": 0, "C": 1, "B/A": -1, "C/A": 0, "C/B": 1}[g] * (-1) ** n
    return col, row


nodes, arrows = {}, []
for name, s in SEQ.items():
    for n in range(-1, 2):
        for g, k in zip(s, s[1:] + (s[0],)):
            m = n + 1 if k == s[0] else n
            p, q = place(g, n), place(k, m)
            if p[0] >= 0 and q[0] <= 6:
                assert 1 <= q[0] - p[0] <= 2
                arrows.append((name, p, q))
                nodes[p], nodes[q] = (g, n), (k, m)
assert len(set(nodes)) == len(nodes) == 11 and len(arrows) == 18
assert len({(p, q) for _, p, q in arrows}) == len(arrows)

ALT = ("A braid of eleven groups in three rows and seven columns, with four kinds of lines. Black solid: A, B, B/A. "
       "Black dashed: A, C, C/A. Colored solid: B, C, C/B. Colored dashed: B/A, C/A, C/B. Each sequence goes on to the "
       "same groups one degree higher. The groups of B and of C/A stand in the middle row, and every group has at "
       "most two arrows in and two arrows out.")
DX, DY = 0.84, 0.95


@figure("a10-lexh-braid", size=(FULL, 2.7), alt=ALT)
def braid(c):
    for name, (a, r), (b, s) in arrows:
        x0, y0, x1, y1 = a * DX, r * DY, b * DX, s * DY
        if r == s:
            p, q = (x0 + 0.36, y0), (x1 - 0.36, y1)
        else:
            t = 0.2 / DY
            p, q = (x0 + t * (x1 - x0), y0 + t * (y1 - y0)), (x1 - t * (x1 - x0), y1 - t * (y1 - y0))
        color, dash = STYLE[name]
        c.arrow(p, q, color=color, dash=dash, width=0.9)
    for (a, r), (g, n) in nodes.items():
        up = {-1: "i-1", 0: "i", 1: "i+1"}[n]
        c.label((a * DX, r * DY), f"H^{{{up}}}({g})", pos="center", size="scriptsize")
