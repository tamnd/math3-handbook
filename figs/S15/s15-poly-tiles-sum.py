"""S15, Chapter 3, fig:poly-tiles-sum.

(2x^2 + x - 3) + (-x^2 + 2x + 1) with tiles: light tiles positive, dark tiles negative. One pair of x^2 tiles and one
pair of unit tiles are zero pairs (ringed). What stays is x^2 + 3x - 2.
"""
from mhb.figlib import WIDE, figure, style

X, U = 1.6, 0.45
P = {"x2": 2, "x": 1, "1": -3}
Q = {"x2": -1, "x": 2, "1": 1}
SUM = {k: P[k] + Q[k] for k in P}
assert SUM == {"x2": 1, "x": 3, "1": -2}


def tile(c, x0, y0, w, h, lab, neg):
    c.region([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="ink" if neg else "accent",
             k=0.55 if neg else 0.85, edge="ink")
    c.label((x0 + w / 2, y0 + h / 2), ("-" if neg else "") + lab, pos="center", size="scriptsize")


SLOTS = {"x2": (0.0, X, X, "x^2", 2), "x": (2 * X + 0.8, U, X, "x", 2), "1": (2 * X + 3 * U + 1.6, U, U, "1", 3)}


def row(c, y, poly):
    """Draw the tiles of poly in a row at height y, each kind in its own column group; return the tile positions."""
    pos = {}
    for kind, (x, w, h, lab, slots) in SLOTS.items():
        n = poly[kind]
        assert abs(n) <= slots
        pos[kind] = []
        for _ in range(abs(n)):
            tile(c, x, y + (X - h) / 2, w, h, lab, n < 0)
            pos[kind].append(x)
            x += w + 0.15
    return pos


@figure("s15-poly-tiles-sum", size=(WIDE, 2.3), alt="Two rows of tiles. The top row shows 2x squared plus x minus 3, with three dark small squares. The bottom row shows minus x squared plus 2x plus 1, with one dark large square. Rings join one light and one dark large square, and one light and one dark small square.")
def tiles_sum(c):
    top = row(c, X + 0.5, P)
    bot = row(c, 0, Q)
    c.label((-0.35, X + 0.5 + X / 2), "p", pos="left")
    c.label((-0.35, X / 2), "q", pos="left")
    # zero pairs: the first x^2 tile of each row, the first unit tile of each row
    x0 = top["x2"][0]
    c.rounded_rect(x0 - 0.08, -0.08, x0 + X + 0.08, 2 * X + 0.58, 0.15, color="accent", width=style.CURVE)
    xu = top["1"][0]
    assert xu == bot["1"][0]
    c.rounded_rect(xu - 0.08, (X - U) / 2 - 0.08, xu + U + 0.08, X + 0.5 + (X + U) / 2 + 0.08, 0.12, color="accent",
                   width=style.CURVE)
