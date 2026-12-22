"""A10, Chapter 8, fig:spsq-edges. The differentials that touch the two edge places of total degree 3."""

from mhb.figlib import FULL, figure

INTO = [(3 - r, r - 1, r) for r in range(2, 9) if 3 - r >= 0]
OUT = [(r, 3 - r + 1, r) for r in range(2, 9) if 3 - r + 1 >= 0]
assert INTO == [(1, 1, 2), (0, 2, 3)] and OUT == [(2, 2, 2), (3, 1, 3), (4, 0, 4)]

ALT = ("A grid of places with p from 0 to 4 and q from 0 to 3. The column p equal to 0 and the row q equal to 0 are shaded. "
       "Two colored arrows end at the place (3, 0): d 2 from (1, 1) and d 3 from (0, 2). Three black arrows leave the "
       "place (0, 3): d 2 to (2, 2), d 3 to (3, 1) and d 4 to (4, 0).")
S = 1.9


@figure("a10-spsq-edges", size=(FULL, 2.7), alt=ALT)
def edges(c):
    c.region([(-0.35, -0.3), (S * 4 + 0.4, -0.3), (S * 4 + 0.4, 0.3), (0.35, 0.3), (0.35, 3.35), (-0.35, 3.35)], color="ink",
             k=0.91)
    for p in range(5):
        for q in range(4):
            c.point((S * p, q), r=1.4, color="muted")
        c.label((S * p, -0.6), str(p), pos="center", size="footnotesize")
    for q in range(4):
        c.label((-0.7, q), str(q), pos="center", size="footnotesize")
    c.label((S * 4 + 0.7, -0.6), "p", pos="center")
    c.label((-0.7, 3.55), "q", pos="center")

    def go(p, q, u, v, r, col, t):
        a, b, x, y = S * p, q, S * u, v
        f = 0.15 / ((x - a) ** 2 + (y - b) ** 2) ** 0.5
        c.arrow((a + f * (x - a), b + f * (y - b)), (x - f * (x - a), y - f * (y - b)), color=col, width=1.0)
        c.label((a + t * (x - a), b + t * (y - b)), f"d_{r}", pos="center", color=col, size="footnotesize", halo=True)

    for p, q, r in OUT:
        go(0, 3, p, q, r, "ink", 0.62 if r == 2 else 0.72 if r == 3 else 0.8)
    for p, q, r in INTO:
        go(p, q, 3, 0, r, "accent", 0.4 if r == 2 else 0.3)
    c.point((S * 3, 0), r=2.8, color="accent")
    c.point((0, 3), r=2.8)
