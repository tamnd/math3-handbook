"""A6, Chapter 3, fig:proj-crt. Z/6 as Z/2 x Z/3, with the two idempotents 3 and 4.

Left: the six elements of Z/6 round a circle. Right: the grid Z/2 x Z/3, each point labelled by the element of Z/6
that goes to it under n -> (n mod 2, n mod 3). The program checks that this map is a bijection and a ring map on
the six elements, that 3 and 4 are idempotents with 3 + 4 = 1 and 3 * 4 = 0 in Z/6, that 3 goes to (1, 0) and 4 to
(0, 1), and that the ideals 3Z/6 = {0, 3} and 4Z/6 = {0, 2, 4} have 2 and 3 elements. So Z/6 = 3Z/6 + 4Z/6 and each
summand is a projective Z/6-module that is not free.
"""

import math

from mhb.figlib import FULL, figure

N = 6
CRT = {n: (n % 2, n % 3) for n in range(N)}
assert len(set(CRT.values())) == N
for a in range(N):
    for b in range(N):
        s, t = CRT[(a + b) % N], CRT[(a * b) % N]
        assert s == ((CRT[a][0] + CRT[b][0]) % 2, (CRT[a][1] + CRT[b][1]) % 3)
        assert t == ((CRT[a][0] * CRT[b][0]) % 2, (CRT[a][1] * CRT[b][1]) % 3)
E1, E2 = 3, 4
assert (E1 * E1) % N == E1 and (E2 * E2) % N == E2
assert (E1 + E2) % N == 1 and (E1 * E2) % N == 0
assert CRT[E1] == (1, 0) and CRT[E2] == (0, 1)
I1 = sorted({(E1 * r) % N for r in range(N)})
I2 = sorted({(E2 * r) % N for r in range(N)})
assert I1 == [0, 3] and I2 == [0, 2, 4]

ALT = ("Left: six points round a circle labelled 0 to 5. The points 0 and 3 are joined by a segment in one colour, "
       "and the points 0, 2, 4 form a triangle in a second colour; 3 and 4 are drawn larger. Right: a grid of two "
       "rows, labelled 0 and 1 for Z over 2, and three columns, labelled 0, 1, 2 for Z over 3. The points carry "
       "the elements of Z over 6: row 0 has 0, 4, 2 and row 1 has 3, 1, 5. The row of 0 times Z over 3 is "
       "marked as 4 Z over 6 = {0, 2, 4}, the column of Z over 2 times 0 as 3 Z over 6 = {0, 3}.")

COL = {E1: "series1", E2: "series2"}


def colour(n):
    if n == E1:
        return COL[E1]
    if n == E2:
        return COL[E2]
    return "ink"


@figure("a6-proj-crt", size=(FULL, 1.9), panels=2, share=False, ratios=(1.0, 1.35), alt=ALT)
def crt(left, right):
    pos = {n: (math.cos(math.pi / 2 - 2 * math.pi * n / N), math.sin(math.pi / 2 - 2 * math.pi * n / N))
           for n in range(N)}
    left.circle((0, 0), 1.0, color="light", width=0.5)
    left.segment(pos[0], pos[3], color=COL[E1], width=0.9)
    left.path([pos[0], pos[2], pos[4]], color=COL[E2], width=0.9, closed=True)
    for n in range(N):
        big = n in (E1, E2)
        lab = str(n) + (" = e" if n == E1 else " = 1 - e" if n == E2 else "")
        left.point(pos[n], lab, pos=(90 - 60 * n) % 360, color=colour(n), r=2.6 if big else 1.8)
    left.label((-1.55, 0.95), r"\mathbb{Z}/6", pos="center")
    g = right
    for (a, b), n in ((v, k) for k, v in CRT.items()):
        x, y = 1.0 * b, 1.0 * (1 - a)
        g.point((x, y), str(n), pos="above right", color=colour(n), r=2.6 if n in (E1, E2) else 1.8)
    g.segment((-0.25, 1.0), (2.25, 1.0), color=COL[E2], width=0.6, dash="dashed")
    g.segment((0.0, -0.25), (0.0, 1.35), color=COL[E1], width=0.6, dash="dashed")
    for b in range(3):
        g.label((b, -0.45), str(b), pos="center", color="muted", size="footnotesize")
    for a in range(2):
        g.label((-0.5, 1 - a), str(a), pos="center", color="muted", size="footnotesize")
    g.label((1.0, -0.85), r"\mathbb{Z}/3", pos="center", color="muted", size="footnotesize")
    g.label((-0.95, 0.5), r"\mathbb{Z}/2", pos="center", color="muted", size="footnotesize")
    g.label((2.45, 1.0), r"4\,\mathbb{Z}/6 = \{0, 2, 4\}", pos="right", color=COL[E2], size="footnotesize")
    g.label((0.0, 1.35), r"3\,\mathbb{Z}/6 = \{0, 3\}", pos="above", color=COL[E1], size="footnotesize")
