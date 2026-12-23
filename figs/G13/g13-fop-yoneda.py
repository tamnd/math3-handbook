"""G13, Chapter 12, fig:fop-yoneda. The morphism x -> x^2 of the affine line on points in Z/4 and Z/2."""

from mhb.figlib import FULL, figure

ROWS = {4: 2.6, 2: 0.0}                            # the height of the row of Z/m
LEFT, RIGHT, HALF = 0.0, 7.2, 1.75                 # the centres of the two columns, and half the width of an oval
START = 3                                          # the element that we follow

assert all((x * x % 4) % 2 == (x % 2) ** 2 % 2 for x in range(4))        # the square commutes
ALT = ("Four ovals in a square. The upper ovals contain the elements 0, 1, 2, 3 of Z/4, and the lower ovals the elements 0 "
       "and 1 of Z/2. Horizontal arrows are the maps of f, and vertical arrows are the maps from T to T prime. The "
       "element 3 is marked: it goes to 1 at the upper right and to 1 at the lower left, and both go to 1 at the lower "
       "right.")


def place(x0, m, a):
    return x0 + (a - (m - 1) / 2) * 0.72, ROWS[m]


@figure("g13-fop-yoneda", size=(FULL, 2.3), alt=ALT)
def yoneda(c):
    for m, y in ROWS.items():
        for x0, f in ((LEFT, START % m), (RIGHT, START**2 % m)):
            c.rounded_rect(x0 - HALF, y - 0.52, x0 + HALF, y + 0.52, 0.5, color="muted", width=0.7)
            for a in range(m):
                hot = a == f
                c.point((place(x0, m, a)[0], y - 0.2), color="accent" if hot else "ink", r=2.4 if hot else 1.6)
                c.label((place(x0, m, a)[0], y - 0.12), str(a), pos="above", gap=3, size="footnotesize",
                        color="accent" if hot else "ink")
        c.arrow((LEFT + HALF + 0.25, y), (RIGHT - HALF - 0.25, y))
    for x0 in (LEFT, RIGHT):
        c.arrow((x0, ROWS[4] - 0.75), (x0, ROWS[2] + 0.75))
    mid = (LEFT + RIGHT) / 2
    c.label((mid, ROWS[4]), r"f_T", pos="above", gap=4)
    c.label((mid, ROWS[2]), r"f_{T'}", pos="above", gap=4)
    c.label((LEFT - HALF, ROWS[4]), "X(T)", pos="left", gap=6)
    c.label((LEFT - HALF, ROWS[2]), "X(T')", pos="left", gap=6)
    c.label((RIGHT + HALF, ROWS[4]), "Y(T)", pos="right", gap=6)
    c.label((RIGHT + HALF, ROWS[2]), "Y(T')", pos="right", gap=6)
