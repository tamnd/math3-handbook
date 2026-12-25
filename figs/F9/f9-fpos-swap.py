"""F9, Chapter 4, fig:fpos-swap. The exchange of 0 and 1 at the place 0 makes two conditions of Fn(2, 2) compatible."""

from itertools import product
from math import cos, pi, sin

from mhb.figlib import FULL, figure, tint

FN = ["".join(s) for s in product(".01", repeat=2)]
POS = {"00": (-3, 0), "01": (-1, 0), "10": (1, 0), "11": (3, 0), "..": (0, 2), "0.": (-3, 1), ".0": (-1, 1), ".1": (1, 1),
       "1.": (3, 1)}
SWAP = {p: {"0": "1", "1": "0", ".": "."}[p[0]] + p[1] for p in FN}
P, Q = "1.", "01"


def extends(q, p):
    return all(b in (".", a) for a, b in zip(q, p))


def compatible(p, q):
    return any(extends(r, p) and extends(r, q) for r in FN)


def size(p):
    return 2 - p.count(".")


assert all(extends(p, q) == extends(SWAP[p], SWAP[q]) for p in FN for q in FN)
assert not compatible(P, Q) and compatible(SWAP[P], Q) and SWAP[P] == "0."

ALT = ("The nine conditions of Fn(2, 2) in three rows, with their order. The box 1 dot is marked p, the box 01 is marked q, "
       "and the box 0 dot is marked i of p. Curved arrows with two tips join 1 dot and 0 dot, 00 and 10, 01 and 11. The box "
       "01 lies below the box 0 dot.")


def arch(x0, x1, y, h, n=40):
    return [((x0 + x1) / 2 - (x1 - x0) / 2 * cos(pi * k / n), y + h * sin(pi * k / n)) for k in range(n + 1)]


@figure("f9-fpos-swap", size=(FULL * 0.85, 2.3), alt=ALT)
def swap(c):
    for p in FN:
        for q in FN:
            if extends(q, p) and size(q) == size(p) + 1:
                on = (p, q) == (SWAP[P], Q)
                c.segment(POS[p], POS[q], color="accent" if on else "light", width=1.2 if on else 0.7)
    for p, h, y in (("0.", 1.55, 1.2), ("00", -0.45, -0.2), ("01", -0.75, -0.2)):
        x0, x1 = POS[p][0], POS[SWAP[p]][0]
        c.curve(arch(x0, x1, y, h), color="ink", width=0.8, dash="dashed", arrow="<->")
    for p in FN:
        x, y = POS[p]
        on = p in (P, Q, SWAP[P])
        c.rounded_rect(x - 0.42, y - 0.17, x + 0.42, y + 0.17, 0.08, color="accent" if on else "ink", width=0.8,
                       fill=tint("accent", 0.8) if on else "white")
        c.label((x, y), "\\mathbb{1}" if p == ".." else p.replace(".", "{\\cdot}"), pos="center", size="footnotesize")
    c.label((3.45, 1), "p", pos="right", size="footnotesize", color="accent", gap=3)
    c.label((-3.45, 1), "i(p)", pos="left", size="footnotesize", color="accent", gap=3)
    c.label((-1.45, 0), "q", pos="left", size="footnotesize", color="accent", gap=2)
    c.label((0, 2.95), "i", pos="center", size="footnotesize")
