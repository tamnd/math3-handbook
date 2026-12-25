"""F9, Chapter 11, fig:dsdt-banach-mazur. Nested intervals of two players."""

from mhb.figlib import FULL, figure

# The intervals of the moves s_0, s_1, s_2, s_3. The moves with an odd index are of II.
MOVES = [(0.8, 9.2), (3.4, 7.4), (4.1, 6.9), (4.75, 6.05)]
POINT = 5.35
F = {0: [1.4, 3.2, 7.6, 8.4], 1: [2.1, 4.6, 6.2, 6.55]}
assert all(a < c and d < b for (a, b), (c, d) in zip(MOVES, MOVES[1:]))
assert all(MOVES[-1][0] < POINT < MOVES[-1][1] for _ in (0,))
for n, pts in F.items():
    a, b = MOVES[2 * n + 1]
    assert not any(a <= p <= b for p in pts)
STEP = 0.85

ALT = ("A horizontal line, and below it four intervals, each inside the one above it. The first and the third interval "
       "are of player I, the second and the fourth of player II. Crosses of the set F0 are on the first interval, and "
       "the second interval contains none of them. Crosses of the set F1 are on the third interval, and the fourth "
       "interval contains none of them. A point x at the bottom is inside all the intervals.")


@figure("f9-dsdt-banach-mazur", size=(FULL * 0.95, 2.3), alt=ALT)
def banach_mazur(c):
    c.segment((0, 0), (10, 0), color="muted", width=0.8)
    for k, (a, b) in enumerate(MOVES):
        y = -STEP * (k + 1)
        mine = k % 2 == 0
        color = "accent" if mine else "ink"
        c.segment((a, y), (b, y), color=color, width=1.8)
        for z in (a, b):
            c.segment((z, y - 0.13), (z, y + 0.13), color=color, width=1.2)
            c.segment((z, y + STEP - 0.05), (z, y + 0.13), color="light", width=0.6)
        c.text((-0.9, y), "I" if mine else "II", size="footnotesize", color=color)
        c.label((-0.3, y), "s_%d" % k, pos="center", size="footnotesize", color=color)
        if mine:
            n = k // 2
            shown = [p for p in F[n] if a < p < b]
            assert shown
            for p in shown:
                c.segment((p - 0.09, y - 0.13), (p + 0.09, y + 0.13), color="ink", width=0.9)
                c.segment((p - 0.09, y + 0.13), (p + 0.09, y - 0.13), color="ink", width=0.9)
            c.label((b, y), "F_%d" % n, pos="right", size="footnotesize", gap=5)
    low = -STEP * 5
    c.segment((POINT, -STEP * 4), (POINT, low), color="muted", width=0.7, dash="dotted")
    c.point((POINT, low), color="ink", r=2.1)
    c.label((POINT, low), "x", pos="right", size="footnotesize", gap=4)
