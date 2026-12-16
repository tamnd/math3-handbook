"""F3, Chapter 5, fig:oar-finite-support. The ordinal omega cubed as the lists (k0, k1, k2), in order.

The lists are compared by k2 first, then k1, then k0. Block k2 = j is a panel of rows; row k1 = i of that panel holds
the points k0 = 0, 1, 2, ... crowding to the right. Each panel is a copy of omega squared, and the panels follow one
another from left to right. The program lists the drawn points in the order of the figure (left panel to right, top
row to bottom, left to right in a row) and checks that this is the order of the lists by k2, then k1, then k0.
"""

from mhb.figlib import FULL, figure

R = 0.7
BLOCKS, ROWS, PTS = 3, 4, 9
W, GAP, DY = 2.6, 0.55, 0.42


def place(k0, k1, k2):
    x = k2 * (W + GAP) + W * (1 - R ** k0)
    y = -k1 * DY
    return x, y


LISTS = [(k0, k1, k2) for k2 in range(BLOCKS) for k1 in range(ROWS) for k0 in range(PTS)]
assert LISTS == sorted(LISTS, key=lambda t: (t[2], t[1], t[0]))
for t, u in zip(LISTS, LISTS[1:]):          # within a row the points go right
    if t[1:] == u[1:]:
        assert place(*t)[0] < place(*u)[0]

ALT = ("Three panels side by side, followed by dots that suggest more panels. Each panel has four rows of dots, and "
       "the dots of each row crowd toward the right edge of the panel. The first dot of some rows is labelled with "
       "its list: (0,0,0) and (1,0,0) in the first row of the first panel, (0,1,0) at the start of its second row, "
       "and (0,0,1) at the start of the second panel.")


@figure("f3-oar-finite-support", size=(FULL, 1.6), alt=ALT)
def finite_support(c):
    for k2 in range(BLOCKS):
        x0 = k2 * (W + GAP)
        c.rounded_rect(x0 - 0.12, -(ROWS - 1) * DY - 0.25, x0 + W + 0.1, 0.25, 0.08, color="light")
        c.label((x0 + W / 2, 0.25), f"k_2 = {k2}", pos="above", size="small")
        for k1 in range(ROWS):
            for k0 in range(PTS):
                c.point(place(k0, k1, k2), r=1.3 if k0 < 5 else 0.8)
        c.label((x0 + W + 0.1, -(ROWS - 1) * DY - 0.25), r"\vdots", pos="below left", size="small")
    c.label(place(0, 0, 0), "(0,0,0)", pos="below", size="tiny")
    c.label(place(1, 0, 0), "(1,0,0)", pos="below", size="tiny")
    c.label(place(0, 1, 0), "(0,1,0)", pos="below", size="tiny")
    c.label(place(0, 0, 1), "(0,0,1)", pos="below", size="tiny")
    xe = BLOCKS * (W + GAP)
    for d in range(3):
        c.point((xe + 0.18 * d, -1.5 * DY / 1), r=0.9, color="muted")
