"""A10, Chapter 12, fig:dcat-t-structure. The standard cut of D(Ab) and the tilted cut."""

from mhb.figlib import FULL, figure

DEGREES = range(-2, 3)
CELLS = [(i, part) for i in DEGREES for part in "tf"]
STANDARD = {c for c in CELLS if c[0] <= 0}
TILTED = {c for c in CELLS if c[0] < 0 or c == (0, "t")}


def shifted(half):
    return {(i - 1, p) for i, p in half}


HEARTS = {"s": STANDARD - shifted(STANDARD), "t": TILTED - shifted(TILTED)}
HEARTS = {k: {c for c in v if c[0] < 2} for k, v in HEARTS.items()}
assert HEARTS == {"s": {(0, "t"), (0, "f")}, "t": {(-1, "f"), (0, "t")}}

ALT = ("Two rows of cells for the degrees minus 2 to 2. Each degree has a cell t and a cell f. In the upper row the cells "
       "up to degree 0 are colored, a thick line separates degree 0 from degree 1, and a frame surrounds the two cells of "
       "degree 0. In the lower row the thick line is in the middle of degree 0, between t and f, and a frame surrounds "
       "the cell f of degree minus 1 and the cell t of degree 0.")
ROWS = ((2.0, STANDARD, HEARTS["s"], r"\text{standard}"), (0.0, TILTED, HEARTS["t"], r"\text{tilted}"))
W, H, GAP = 0.82, 0.62, 0.22


def left(i, part):
    return (2 * W + GAP) * (i + 2) + (W if part == "f" else 0)


@figure("a10-dcat-t-structure", size=(FULL, 2.6), alt=ALT)
def t_structure(c):
    for y, half, heart, name in ROWS:
        for i, part in CELLS:
            x = left(i, part)
            c.region([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="accent" if (i, part) in half else "muted",
                     k=0.75 if (i, part) in half else 0.92, edge="muted", width=0.6)
            c.label((x + W / 2, y + H / 2), part, pos="center", size="small")
        a = min(left(*h) for h in heart)
        b = max(left(*h) for h in heart) + W
        c.polygon([(a - 0.07, y - 0.12), (b + 0.07, y - 0.12), (b + 0.07, y + H + 0.12), (a - 0.07, y + H + 0.12)],
                  color="ink", width=1.4)
        cut = max(left(*h) for h in half) + W + (GAP / 2 if name.endswith("standard}") else 0)
        c.segment((cut, y - 0.42), (cut, y + H + 0.42), color="accent", width=1.8)
        c.label((cut - 0.15, y + H + 0.36), r"\mathcal{T}^{\le 0}", pos="left", size="small", color="accent", gap=1)
        c.label((cut + 0.15, y + H + 0.36), r"\mathcal{T}^{\ge 1}", pos="right", size="small", gap=1)
        c.label((-0.3, y + H / 2), name, pos="left", size="small")
    for i in DEGREES:
        c.label((left(i, "f"), -0.75), str(i), pos="center", size="small", color="muted")
