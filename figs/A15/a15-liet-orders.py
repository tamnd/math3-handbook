"""A15, Chapter 9, fig:liet-orders. The choices of hyperbolic pairs for Sp_4(3) and O_4^-(2)."""

from itertools import product

from mhb.figlib import FULL, figure, tint


def alt3(x, y):
    return sum(x[i] * y[i + 1] - x[i + 1] * y[i] for i in range(0, len(x), 2)) % 3


def q2(x):
    return (x[0] * x[1] + x[2] + x[2] * x[3] + x[3]) % 2


def pairs(vectors, iso, form):
    first = [v for v in vectors if any(v) and iso(v)]
    second = {sum(iso(w) and form(v, w) == 1 for w in vectors) for v in first}
    assert len(second) == 1
    return len(first), second.pop()


F3 = {n: list(product(range(3), repeat=n)) for n in (2, 4)}
F2 = list(product(range(2), repeat=4))
assert pairs(F3[4], lambda v: True, alt3) == (80, 27) and pairs(F3[2], lambda v: True, alt3) == (8, 3)
assert pairs(F2, lambda v: q2(v) == 0, lambda v, w: (q2(tuple((a + b) % 2 for a, b in zip(v, w))) + q2(v) + q2(w)) % 2) == (5, 4)
assert 80 * 27 * 8 * 3 == 51840 and 5 * 4 * 6 == 120
ROWS = [(r"\mathrm{Sp}_4(3)", [("e_1", "80", "accent"), ("f_1", "27", "accent"), ("e_2", "8", "accent"), ("f_2", "3", "accent")], "51840"),
        (r"\mathrm{O}_4^-(2)", [("e_1", "5", "accent"), ("f_1", "4", "accent"), (r"N(z)", "6", "muted")], "120")]
ALT = ("Two rows of boxes. The top row, for Sp_4(3), has the boxes e_1, f_1, e_2, f_2 with the numbers 80, 27, 8 and 3 below them, and the product 51840. The bottom "
       "row, for O_4^-(2), has the boxes e_1, f_1 with the numbers 5 and 4 and a wide gray box N(z) with the number 6, and the product 120. Braces join e_1, f_1 "
       "and, in the top row, e_2, f_2.")


@figure("a15-liet-orders", size=(FULL * 0.9, 2.2), alt=ALT)
def orders(c):
    for i, (name, boxes, total) in enumerate(ROWS):
        y = -2.6 * i
        c.label((-1.3, y + 0.4), name, pos="center", size="small")
        x = 0.2
        for k, (s, number, color) in enumerate(boxes):
            w = 1.3 if color == "accent" else 2.9
            c.polygon([(x, y), (x + w, y), (x + w, y + 0.8), (x, y + 0.8)], fill=tint(color, 0.8), color=color, width=0.9)
            c.label((x + w / 2, y + 0.4), s, pos="center", size="small")
            c.label((x + w / 2, y - 0.38), number, pos="center", size="small")
            if k:
                c.label((x - 0.15, y - 0.38), r"\cdot", pos="center", size="small")
            if k % 2 and color == "accent":
                c.brace((x - 1.6, y + 0.92), (x + w, y + 0.92), "", color="muted", amplitude=3.0)
            x += w + 0.3
        c.label((x + 0.05, y - 0.38), "=", pos="center", size="small")
        c.label((x + 0.9, y - 0.38), total, pos="center", size="small")
