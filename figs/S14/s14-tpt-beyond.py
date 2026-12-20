"""S14, Chapter 4, fig:tpt-beyond. Extrapolation: the heights 86 cm at age 2 and 114 cm at age 6, the line
y = 7x + 72 through them, its absurd value 282 cm at age 30, and a dotted level at 170 cm."""

from mhb.figlib import FULL, figure
from _s14 import dot, line, plane

P1, P2 = (2, 86), (6, 114)
M = (P2[1] - P1[1]) // (P2[0] - P1[0])
B = P1[1] - M * P1[0]
BOX = (0, 32, 0, 300)


@figure("s14-tpt-beyond", size=(FULL * 0.7, 2.6), alt="A coordinate plane with the age in years across, from 0 to 32, and the height in cm up, from 0 to 300. Dots mark (2, 86) and (6, 114) near the left. A line through them rises steadily to a hollow dot at (30, 282). A dotted horizontal line marks the height 170.")
def beyond(c):
    assert (M, B) == (7, 72)
    P = plane(c, *BOX, ux=0.12, uy=0.0085, xstep=2, ystep=20, xevery=5, yevery=5)
    line(c, P, M, B, BOX)
    c.path([P((0, 170)), P((32, 170))], color="ink", width=0.8, dash="dotted")
    c.label(P((32, 170)), "170", pos="right", size="scriptsize", gap=2)
    for p in (P1, P2):
        dot(c, P, p, check=(M, B))
    c.label(P(P2), "(6, 114)", pos="below right", size="scriptsize", gap=4)
    c.label(P(P1), "(2, 86)", pos="below right", size="scriptsize", gap=4)
    dot(c, P, (30, 282), hollow=True, label="(30, 282)", pos="above left", check=(M, B), size="scriptsize")
