"""F9, Chapter 4, fig:fpos-fn22. The nine conditions of Fn(2, 2) with their order and a maximal antichain."""

from itertools import product

from mhb.figlib import FULL, figure, tint

P = list(product(".01", repeat=2))
POS = {("0", "."): (-3, 1), (".", "0"): (-1, 1), (".", "1"): (1, 1), ("1", "."): (3, 1), (".", "."): (0, 2),
       ("0", "0"): (-3, 0), ("0", "1"): (-1, 0), ("1", "0"): (1, 0), ("1", "1"): (3, 0)}
A = [("0", "."), ("1", "0"), ("1", "1")]


def extends(q, p):
    return all(b in (".", a) for a, b in zip(q, p))


def compatible(p, q):
    return any(extends(r, p) and extends(r, q) for r in P)


def size(p):
    return sum(a != "." for a in p)


EDGES = [(p, q) for p in P for q in P if extends(q, p) and size(q) == size(p) + 1]
assert len(P) == 9 and set(POS) == set(P) and len(EDGES) == 12
assert not any(compatible(p, q) for p in A for q in A if p != q) and all(any(compatible(p, a) for a in A) for p in P)


def name(p):
    return "\\mathbb{1}" if size(p) == 0 else "".join("{\\cdot}" if a == "." else a for a in p)


ALT = ("Nine boxes in three rows. Top row: the empty condition. Middle row: the conditions 0 dot, dot 0, dot 1 and 1 dot. "
       "Bottom row: 00, 01, 10 and 11. Lines go from the top box to each middle box, and from each middle box to the two "
       "conditions below that extend it. The boxes 0 dot, 10 and 11 are coloured.")


@figure("f9-fpos-fn22", size=(FULL * 0.8, 1.75), alt=ALT)
def fn22(c):
    for p, q in EDGES:
        c.segment(POS[p], POS[q], color="muted", width=0.6)
    for p in P:
        x, y = POS[p]
        w, h = 0.42, 0.17
        c.rounded_rect(x - w, y - h, x + w, y + h, 0.08, color="accent" if p in A else "ink", width=0.8,
                       fill=tint("accent", 0.8) if p in A else "white")
        c.label((x, y), name(p), pos="center", size="footnotesize")
