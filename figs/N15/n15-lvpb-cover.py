"""N15, Chapter 6, fig:lvpb-cover. The differences on the overlaps of a cover, and the smooth splitting for two sets.

The program checks that the three discs have a common part, and that h_1 - h_2 is 1 on the overlap of the intervals.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R = 1.35
CENTERS = [0.95 * np.array([np.cos(np.radians(w)), np.sin(np.radians(w))]) for w in (150, 30, 270)]
assert all(np.linalg.norm(m) < R for m in CENTERS)
OVER = 0.7
x = np.linspace(-2.2, 2.2, 441)


def phi2(t):
    u = np.clip((t + 0.5) / 1.0, 0, 1)
    return u * u * (3 - 2 * u)


h1, h2 = phi2(x), -(1 - phi2(x))
both = np.abs(x) < OVER
assert np.allclose((h1 - h2)[both], 1) and np.allclose(phi2(np.array([-OVER, OVER])), (0, 1))

ALT = ("Two pictures. Left: three discs U_1, U_2 and U_3 that overlap in pairs, with the labels g_12, g_23 and g_31 on "
       "the overlaps. The part that lies in all three discs is darker, and a line leads from it to the "
       "equation g_12 + g_23 + g_31 = 0. Right: two intervals U_1 and U_2 on a line that overlap in the middle. Over "
       "U_1 the curve h_1 goes from 0 up to 1. Over U_2 the curve h_2 goes from -1 up to 0. A double arrow between "
       "them in the overlap has the length 1. A dashed curve phi_1 goes from 1 down to 0.")


@figure("n15-lvpb-cover", size=(WIDE * 1.15, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def cover(a, b):
    a.view(-2.5, 2.5, -3.15, 2.15)
    for m in CENTERS:
        a.circle(m, R, color="accent", width=0.9)
    grid = np.linspace(0, 2 * np.pi, 361)
    rad = []
    for w in grid:
        d = np.array([np.cos(w), np.sin(w)])
        rad.append(min(m @ d + np.sqrt((m @ d) ** 2 - m @ m + R ** 2) for m in CENTERS))
    a.region(np.column_stack([rad * np.cos(grid), rad * np.sin(grid)]), k=0.55)
    for m, s in zip(CENTERS, "123"):
        a.label((-0.6, -1.5) if s == "3" else 1.75 * m, f"U_{s}", pos="center", size="footnotesize")
    for i, j in ((0, 1), (1, 2), (2, 0)):
        m = CENTERS[i] + CENTERS[j]
        a.label(0.8 * m, f"g_{{{i + 1}{j + 1}}}", pos="center", size="footnotesize")
    a.path([(0.05, -0.2), (0.05, -2.5)], color="muted", width=0.5)
    a.label((0.05, -2.8), r"g_{12} + g_{23} + g_{31} = 0", pos="center", size="footnotesize")
    b.view(-2.9, 2.9, -2.6, 1.75)
    b.path([(-2.45, 0), (2.6, 0)], color="muted", width=0.5, arrow="->")
    b.path([(-2.2, -2.0), (OVER, -2.0)], color="ink", width=1.4)
    b.path([(-OVER, -1.65), (2.2, -1.65)], color="ink", width=1.4)
    b.label((-1.6, -2.0), "U_1", pos="below", size="footnotesize")
    b.label((1.6, -1.65), "U_2", pos="below", size="footnotesize")
    for y in (1, -1):
        b.path([(-2.45, y), (2.45, y)], color="light", width=0.5)
        b.label((-2.45, y), str(y), pos="left", size="footnotesize")
    b.label((-2.45, 0), "0", pos="left", size="footnotesize")
    one, two = x < OVER, x > -OVER
    b.path(np.column_stack([x, 1 - phi2(x)]), color="muted", width=0.9, dash="dashed")
    b.path(np.column_stack([x[one], h1[one]]), color="accent", width=1.5)
    b.path(np.column_stack([x[two], h2[two]]), color="ink", width=1.5)
    b.label((OVER, 1), "h_1", pos="above", size="footnotesize", color="accent")
    b.label((0.72, -0.3), "h_2", pos="below", size="footnotesize")
    b.label((-1.5, 1), r"\varphi_1", pos="above", size="footnotesize", color="muted")
    b.arrow((0, -0.46), (0, 0.46), color="ink", width=0.7, both=True)
    b.label((-0.02, -0.2), "1", pos="left", size="footnotesize", gap=3)
    a.caption, b.caption = "three sets", "two intervals"
