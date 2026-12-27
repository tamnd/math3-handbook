"""F8, Chapter 1, fig:mstr-names. The order of the integers without names and with the names c_0 and c_3.

The program checks on a long interval that a shift by k keeps the order for each k, and that the shift by 0 is the
only one that fixes the two points with names.
"""

from mhb.figlib import FULL, figure

LO, HI = -2, 5                       # the eight points of the picture
NAMED = {0: "c_0", 3: "c_3"}
SHOWN = range(LO, HI + 1)
assert len(SHOWN) == 8

LONG = range(-20, 21)
SHIFTS = [k for k in range(-5, 6) if all((x < y) == (x + k < y + k) for x in LONG for y in LONG)]
assert SHIFTS == list(range(-5, 6))
assert [k for k in SHIFTS if all(n + k == n for n in NAMED)] == [0]

ALT = ("Two copies of a row of eight points, the integers from -2 to 5. Above: an arc with an arrow goes from each "
       "point to the next one. Below: the points 0 and 3 are colored and have the names c_0 and c_3, and only these "
       "two points have an arc, which is dashed and leads away from the point with the name.")


@figure("f8-mstr-names", size=(FULL * 0.95, 2.1), alt=ALT)
def names(c):
    top, low = 1.75, 0.0

    def arc(n, y, **kw):
        a, h = 0.1, 0.42
        pts = [(n + a + (1 - 2 * a) * t / 20, y + 0.1 + h * 4 * (t / 20) * (1 - t / 20)) for t in range(21)]
        c.polyline(pts, arrow="->", **kw)

    for y in (top, low):
        c.segment((LO - 0.7, y), (HI + 0.7, y), color="muted", width=0.7)
    for n in SHOWN:
        c.point((n, top), r=2.2)
        c.label((n, top), str(n), pos="below", size="footnotesize", gap=4)
        if n < HI:
            arc(n, top, color="ink", width=0.7)
        named = n in NAMED
        c.point((n, low), r=2.8 if named else 2.2, color="accent" if named else "ink")
        c.label((n, low), NAMED.get(n, str(n)), pos="below", size="small" if named else "footnotesize", gap=4,
                color="accent" if named else "ink")
        if named:
            arc(n, low, color="accent", width=0.8, dash="dashed")
    c.label((LO - 0.8, top), r"(\mathbb{Z}, <)", pos="left", size="footnotesize", gap=2)
    c.label((LO - 0.8, low), r"(\mathbb{Z}, <, 0, 3)", pos="left", size="footnotesize", gap=2)
