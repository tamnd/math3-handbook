"""F9, Chapter 4, fig:fpos-embedding. Fn(2, 2) and the binary tree of height 2 have the same dense part."""

from itertools import product

from mhb.figlib import FULL, figure, tint

FN = ["".join(s) for s in product(".01", repeat=2)]
TREE = [s for s in FN if not s.startswith(".") or s == ".."]
LEAVES = ["00", "01", "10", "11"]
POS = {"00": (-3, 0), "01": (-1, 0), "10": (1, 0), "11": (3, 0), "..": (0, 2), "0.": (-3, 1), ".0": (-1, 1), ".1": (1, 1),
       "1.": (3, 1)}


def extends(q, p):
    return all(b in (".", a) for a, b in zip(q, p))


def size(p):
    return 2 - p.count(".")


assert len(FN) == 9 and len(TREE) == 7
assert all(any(extends(q, p) for q in LEAVES) for p in FN)

ALT = ("Two diagrams side by side. Left: the nine conditions of Fn(2, 2) in three rows. Right: the seven sequences of length "
       "at most 2: the empty one, 0 and 1, and 00, 01, 10 and 11. In both diagrams the bottom row 00, 01, 10, 11 is "
       "coloured.")


@figure("f9-fpos-embedding", size=(FULL * 0.98, 1.6), panels=2, alt=ALT)
def embedding(a, b):
    for c, elements in ((a, FN), (b, TREE)):
        place = dict(POS)
        if c is b:
            place["0."], place["1."] = (-2, 1), (2, 1)
        for p in elements:
            for q in elements:
                if extends(q, p) and size(q) == size(p) + 1:
                    c.segment(place[p], place[q], color="muted", width=0.6)
        for p in elements:
            x, y = place[p]
            on = p in LEAVES
            c.rounded_rect(x - 0.6, y - 0.2, x + 0.6, y + 0.2, 0.08, color="accent" if on else "ink", width=0.8,
                           fill=tint("accent", 0.8) if on else "white")
            s = p.rstrip(".") if c is b else p
            c.label((x, y), "\\mathbb{1}" if p == ".." else s.replace(".", "{\\cdot}"), pos="center", size="footnotesize")
    a.caption = "$\\operatorname{Fn}(2, 2)$"
    b.caption = "the tree of height 2"
