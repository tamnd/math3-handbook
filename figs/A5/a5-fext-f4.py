"""A5, Chapter 1, fig:fext-f4. The field F_4 = F_2(alpha) with alpha^2 = alpha + 1.

Left and middle: the addition and multiplication tables, each cell shaded by its entry. Right: the three nonzero
elements on a circle, with an arrow from each to its product by alpha. The program computes the tables from the rule
alpha^2 = alpha + 1, and checks that multiplication by alpha permutes 1, alpha, alpha + 1 in one cycle of length 3.
"""

import math

from mhb.figlib import FULL, figure, tint

ELEMS = [(0, 0), (1, 0), (0, 1), (1, 1)]   # (a, b) is a + b alpha
NAMES = ["0", "1", r"\alpha", r"\alpha+1"]


def add(u, v):
    return ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)


def mul(u, v):
    a, b = u
    c, d = v
    return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)   # alpha^2 = 1 + alpha


ADD = [[ELEMS.index(add(u, v)) for v in ELEMS] for u in ELEMS]
MUL = [[ELEMS.index(mul(u, v)) for v in ELEMS] for u in ELEMS]
CYCLE = [1]
while len(CYCLE) < 4:
    CYCLE.append(MUL[2][CYCLE[-1]])
assert CYCLE == [1, 2, 3, 1]          # 1 -> alpha -> alpha + 1 -> 1
COL = ["white", tint("series1", 0.75), tint("series2", 0.7), tint("series3", 0.7)]

ALT = ("Three panels. Left: the four by four addition table of 0, 1, alpha and alpha plus 1. Middle: the "
       "multiplication table. Each cell is shaded by its entry. Right: 1, alpha and alpha plus 1 on a circle, with "
       "arrows from 1 to alpha, from alpha to alpha plus 1, and from alpha plus 1 back to 1, each labelled times "
       "alpha.")


def grid(c, table, op):
    n = 4
    c.label((-0.55, n + 0.45), op, pos="center", size="footnotesize")
    for i in range(n):
        y = n - 1 - i
        c.label((-0.55, y + 0.5), NAMES[i], pos="center", size="scriptsize")
        c.label((i + 0.5, n + 0.45), NAMES[i], pos="center", size="scriptsize")
        for j in range(n):
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="muted", width=0.4,
                   fill=COL[table[i][j]])
            c.label((j + 0.5, y + 0.5), NAMES[table[i][j]], pos="center", size="scriptsize")
    c.path([(0, 0), (n, 0), (n, n), (0, n)], closed=True, color="ink", width=0.8)


@figure("a5-fext-f4", size=(FULL, 2.2), panels=3, ratios=(1, 1, 0.9), share=False, alt=ALT)
def f4(a, b, c):
    grid(a, ADD, "+")
    grid(b, MUL, r"\cdot")
    pos = {k: (1.4 * math.cos(math.radians(90 + 120 * i)), 1.4 * math.sin(math.radians(90 + 120 * i)))
           for i, k in enumerate(CYCLE[:3])}
    for k in CYCLE[:3]:
        c.point(pos[k], color="ink", r=2.2)
        x, y = pos[k]
        c.label(pos[k], NAMES[k], pos=math.degrees(math.atan2(y, x)), size="footnotesize")
    for s, t in zip(CYCLE, CYCLE[1:]):
        p, q = pos[s], pos[t]
        a0 = math.degrees(math.atan2(p[1], p[0]))
        c.arc((0, 0), 1.4, a0 + 14, a0 + 106, color="ink", width=0.9, arrow="->")
        m = math.radians(a0 + 60)
        c.label((1.4 * math.cos(m), 1.4 * math.sin(m)), r"\cdot\alpha", pos=math.degrees(m), color="ink",
                size="scriptsize")
