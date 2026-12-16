"""D2, Chapter 12, fig:lgi-forests. The 8 rooted forests on {1, 2, 3, 4} with the roots 1 and 2.

The method: the program gives each of the vertices 3 and 4 a parent among the other three vertices, 9 choices, and
keeps the choices in which following parents from 3 and from 4 reaches a root; only the choice 3 -> 4, 4 -> 3 fails.
It checks that 8 = k n^(n-k-1) forests remain for n = 4 and k = 2, as thm:lgi-forests says, and sorts them into the
4 forests in which 3 and 4 are both children of roots and the 4 in which one hangs below the other. Roots are squares;
the forests of the two rows have their own colours, each forest on a light box.
"""

from itertools import product

from mhb.figlib import FULL, figure, style, tint

ROOTS = (1, 2)


def reaches_root(par, v):
    seen = set()
    while v not in ROOTS:
        if v in seen:
            return False
        seen.add(v)
        v = par[v]
    return True


FORESTS = []
for p3, p4 in product([1, 2, 4], [1, 2, 3]):
    par = {3: p3, 4: p4}
    if reaches_root(par, 3) and reaches_root(par, 4):
        FORESTS.append(par)
assert len(FORESTS) == 2 * 4 ** (4 - 2 - 1) == 8
FLAT = [f for f in FORESTS if f[3] in ROOTS and f[4] in ROOTS]
CHAIN = [f for f in FORESTS if f not in FLAT]
assert len(FLAT) == 4 and len(CHAIN) == 4


def positions(par):
    pos = {1: (0.0, 0.0), 2: (0.75, 0.0)}
    if par in FLAT:
        for r in ROOTS:
            kids = sorted(v for v in (3, 4) if par[v] == r)
            for i, v in enumerate(kids):
                pos[v] = (pos[r][0] + (i - (len(kids) - 1) / 2) * 0.36, -0.5)
    else:
        top = 3 if par[3] in ROOTS else 4
        low = 7 - top
        pos[top] = (pos[par[top]][0], -0.45)
        pos[low] = (pos[par[top]][0], -0.9)
    return pos


ALT = ("Eight forests in two rows of four, on the vertices 1 to 4, with 1 and 2 drawn as squares at the top. In the first "
       "row 3 and 4 hang directly from the roots: both from 1, 3 from 1 and 4 from 2, 3 from 2 and 4 from 1, and both "
       "from 2. In the second row they form a chain of two below one root: 4 below 3 below 1, 4 below 3 below 2, 3 below "
       "4 below 1, and 3 below 4 below 2.")


@figure("d2-lgi-forests", size=(FULL * 0.9, 2.3), alt=ALT)
def forests(c):
    order = sorted(FLAT, key=lambda f: (f[3], f[4])) + sorted(CHAIN, key=lambda f: (f[3] in ROOTS and -1, f[3], f[4]))
    for k, par in enumerate(order):
        col = "series1" if k < 4 else "series2"
        ox, oy = (k % 4) * 1.55, -(k // 4) * 1.5
        pos = positions(par)
        c.rounded_rect(ox - 0.33, oy - 1.1, ox + 1.08, oy + 0.24, 0.1, color=None, fill=tint(col, 0.9), layer=0)
        for v, p in par.items():
            (x0, y0), (x1, y1) = pos[p], pos[v]
            c.segment((ox + x0, oy + y0), (ox + x1, oy + y1), color=col, width=style.CURVE)
        for v, (x, y) in pos.items():
            q = (ox + x, oy + y)
            if v in ROOTS:
                s = 0.12
                c.polygon([(q[0] - s, q[1] - s), (q[0] + s, q[1] - s), (q[0] + s, q[1] + s), (q[0] - s, q[1] + s)],
                          color=col, fill=f"{col}!15", width=style.VECTOR)
            else:
                c.circle(q, 0.12, color=col, width=style.VECTOR, fill="white")
            c.label(q, str(v), pos="center", size="scriptsize")
