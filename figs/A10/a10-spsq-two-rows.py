"""A10, Chapter 8, fig:spsq-two-rows. A page with the rows 0 and 2, and one part of its long exact sequence."""

from mhb.figlib import FULL, figure

rows = (0, 2)
live = {r for r in range(2, 9) for q in rows if q - r + 1 in rows}
assert live == {3} and 1 + 2 == 3 + 0 and (1 + 3, 2 - 2) == (4, 0)

ALT = ("A page with p from 0 to 5. The rows q equal to 0 and q equal to 2 have dots, and the row between them has the "
       "number 0 at each place. Three parallel arrows d 3 go from the upper row to the lower row, three places to the "
       "right. The one from (1, 2) to (4, 0) is colored. A dashed colored arrow goes from (3, 0) up to (1, 2), and H 3 is "
       "written in its middle.")
S = 1.7


@figure("a10-spsq-two-rows", size=(FULL, 2.2), alt=ALT)
def two(c):
    H = 1.2

    def go(p, q, col, w, dash="solid"):
        a, b, x, y = S * p[0], H * p[1], S * q[0], H * q[1]
        f = 0.16 / ((x - a) ** 2 + (y - b) ** 2) ** 0.5
        c.arrow((a + f * (x - a), b + f * (y - b)), (x - f * (x - a), y - f * (y - b)), color=col, width=w, dash=dash)

    for p in range(3):
        go((p, 2), (p + 3, 0), "accent" if p == 1 else "muted", 1.2 if p == 1 else 0.7)
    go((3, 0), (1, 2), "accent", 1.2, "dashed")
    for p in range(6):
        for q in rows:
            c.point((S * p, H * q), r=2.6 if (p, q) in ((3, 0), (1, 2), (4, 0)) else 1.8)
        c.label((S * p, H), "0", pos="center", size="footnotesize", color="muted", halo=True)
        c.label((S * p, -0.45), str(p), pos="center", size="footnotesize")
    for q in range(3):
        c.label((-0.75, H * q), str(q), pos="center", size="footnotesize")
    c.label((S * 5 + 0.65, -0.45), "p", pos="center")
    c.label((-0.75, 2 * H + 0.55), "q", pos="center")
    c.label((S * 2.35, H * 0.65), "H^3", pos="center", color="accent", halo=True)
    c.label((S * 3.4, H * 0.4), "d_3", pos="above right", color="accent")
    c.label((S * 1, 2 * H + 0.12), "E_2^{1,2}", pos="above", size="footnotesize")
