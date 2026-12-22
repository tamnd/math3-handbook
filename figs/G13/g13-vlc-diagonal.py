"""G13, Chapter 6, fig:vlc-diagonal. The diagonal of the line with two origins in the four planes of the product."""

from mhb.figlib import FULL, figure, tint

R, GAP = 1.0, 2.9
PLANES = [(1, 1), (1, 2), (2, 1), (2, 2)]
# A pair (o_i, o_j) lies on the diagonal exactly for i = j. A point t != 0 is the same point in both lines.
MISSING = [ij for ij in PLANES if ij[0] != ij[1]]
assert MISSING == [(1, 2), (2, 1)]

ALT = ("Four squares in a row, each with two thin axes and a diagonal line. In the first and the last square the line is "
       "complete, with a filled point at the centre. In the two middle squares there is an open circle at the centre.")


@figure("g13-vlc-diagonal", size=(FULL, 1.9), alt=ALT)
def diagonal(c):
    for n, (i, j) in enumerate(PLANES):
        x = n * GAP
        c.polygon([(x - R, -R), (x + R, -R), (x + R, R), (x - R, R)], fill=tint("accent", 0.93), color="muted", width=0.5)
        c.segment((x - R, 0), (x + R, 0), color="muted", width=0.5)
        c.segment((x, -R), (x, R), color="muted", width=0.5)
        missing = (i, j) in MISSING
        e = 0.07 if missing else 0
        for s in (-1, 1):
            c.segment((x + s * R, s * R), (x + s * e, s * e), color="accent", width=1.4)
        c.point((x, 0), color="accent", hollow=missing, r=2.6)
        c.label((x, -R), f"U_{i} \\times U_{j}", pos="below", gap=6)
        c.label((x, R), f"(o_{i}, o_{j})", pos="above", gap=5, color="accent" if missing else "ink", size="footnotesize")
