"""A8, Chapter 11, fig:modr-map. Where the theory of this chapter goes next.

A diagram of boxes: the tools of this chapter (Brauer characters, the matrices D and C, blocks) lead to two
further subjects, Green's correspondence and Brauer's main theorems, which both lead to A26
Representations of Finite Groups of Lie Type. The program checks that the arrows join existing boxes and that the graph has no cycle.
"""

from mhb.figlib import FULL, figure, tint

BOX = {
    "chap": ((0.2, 1.2, 4.0, 2.6), "This chapter: Brauer characters, D, C, blocks", "series1"),
    "green": ((5.0, 2.2, 8.6, 3.4), "Green's correspondence", "series2"),
    "brauer": ((5.0, 0.4, 8.6, 1.6), "Brauer's main theorems", "series2"),
    "later": ((9.6, 1.2, 13.2, 2.6), "A26 Representations of Finite Groups of Lie Type", "series3"),
}
EDGES = [("chap", "green"), ("chap", "brauer"), ("green", "later"), ("brauer", "later")]
assert all(a in BOX and b in BOX for a, b in EDGES)
ORDER = ["chap", "green", "brauer", "later"]
assert all(ORDER.index(a) < ORDER.index(b) for a, b in EDGES)

ALT = ("Four boxes joined by arrows from left to right. The first box says: this chapter, Brauer characters, D, C, "
       "blocks. Two arrows go from it to the boxes Green's correspondence and Brauer's main theorems, one above "
       "the other. Arrows go from both of these to the last box, A26 Representations of Finite Groups of "
       "Lie Type.")


@figure("a8-modr-map", size=(FULL, 1.5), alt=ALT)
def roadmap(c):
    c.view(0.0, 13.4, 0.1, 3.7)
    for (x0, y0, x1, y1), words, col in BOX.values():
        c.rounded_rect(x0, y0, x1, y1, 0.2, color=col, width=0.7, fill=tint(col, 0.85))
    c.text((2.1, 2.2), "This chapter:", size="footnotesize")
    c.text((2.1, 1.65), "Brauer characters, $D$, $C$, blocks", size="scriptsize")
    c.text((6.8, 2.8), "Green's correspondence", size="footnotesize")
    c.text((6.8, 1.0), "Brauer's main theorems", size="footnotesize")
    c.text((11.4, 2.3), "A26", size="footnotesize")
    c.text((11.4, 1.85), "Representations of Finite", size="scriptsize")
    c.text((11.4, 1.5), "Groups of Lie Type", size="scriptsize")
    for a, b in EDGES:
        (ax0, ay0, ax1, ay1), _, _ = BOX[a]
        (bx0, by0, bx1, by1), _, _ = BOX[b]
        c.arrow((ax1 + 0.05, (ay0 + ay1) / 2), (bx0 - 0.05, (by0 + by1) / 2), color="muted", width=0.7)
