"""F9, Chapter 4, fig:fpos-filter. A filter in a small part of a poset, with a common extension of two members."""

from mhb.figlib import FULL, figure

POS = {"1": (0, 3), "p": (-1.6, 2), "q": (1.6, 2), "r": (0, 1), "s": (3.2, 1), "u": (-3.2, 1), "t": (0, 0),
       "v": (3.2, 0), "w": (-3.2, 0)}
UP = {"p": "1", "q": "1", "r": "pq", "s": "q", "u": "p", "t": "r", "v": "s", "w": "u"}
G = {"1", "p", "q", "r"}


def above(x):
    return {x}.union(*(above(y) for y in UP.get(x, "")))


assert above("r") == G and all(above(x) <= G for x in G)
assert not any({"r", "s"} <= above(x) for x in POS)      # r and s are incompatible

ALT = ("A diagram of nine conditions. The largest element 1 is at the top, p and q are below it, and r is below both "
       "p and q. A coloured region contains 1, p, q and r. Outside the region: s below q, a condition below p, one "
       "more condition below each of these two, and t below r.")


@figure("f9-fpos-filter", size=(FULL * 0.75, 2.1), alt=ALT)
def filt(c):
    c.region([(0, 3.45), (2.25, 2.0), (0, 0.5), (-2.25, 2.0)], color="accent", edge="accent", width=0.7)
    for x, ups in UP.items():
        for y in ups:
            on = x in G
            c.segment(POS[y], POS[x], color="accent" if on else "muted", width=1.0 if on else 0.6)
    for x, p in POS.items():
        c.point(p, r=2.3 if x in G else 1.8, color="accent" if x in G else "ink")
    for x, side in (("p", "right"), ("q", "left"), ("r", "right"), ("s", "right"), ("t", "right")):
        c.label(POS[x], x, pos=side, size="footnotesize", gap=12 if x in "pq" else 5)
    c.label(POS["1"], "\\mathbb{1}", pos="right", size="footnotesize", gap=6)
    c.label((-2.3, 2.9), "G", pos="center", size="footnotesize", color="accent")
