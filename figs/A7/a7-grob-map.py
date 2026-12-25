"""A7, Chapter 13, fig:grob-map. How the parts of the chapter depend on one another.

Nine boxes in four rows. The program checks that the arrows go down or across, so that the map has no circle.
"""

from mhb.figlib import WIDE, figure, tint

HH = 0.46
BOX = {"ord": (0.0, 3.6, 2.0, "monomial orders"), "div": (3.6, 3.6, 1.5, "division"), "bas": (1.8, 2.4, 2.1, "Gröbner bases"),
       "buc": (5.4, 2.4, 2.9, "Buchberger's algorithm"), "mem": (-0.9, 1.1, 1.9, "membership"),
       "eli": (2.0, 1.1, 1.6, "elimination"), "hil": (4.9, 1.1, 2.1, "Hilbert functions"),
       "rad": (-0.9, -0.1, 1.9, "zeros, radicals"), "int": (2.0, -0.1, 2.7, "intersections, quotients")}
ARROWS = [("ord", "div"), ("ord", "bas"), ("div", "bas"), ("buc", "bas"), ("bas", "mem"), ("bas", "eli"), ("bas", "hil"),
          ("mem", "rad"), ("eli", "int")]
left = set(BOX)
while left:
    free = {b for b in left if not any(v == b and u in left for u, v in ARROWS)}
    assert free, "the map has a circle"
    left -= free

ALT = ("Nine boxes. Top row: monomial orders with an arrow to division. Both have arrows to Gröbner bases in the second row, "
       "and so has Buchberger's algorithm to the right. From Gröbner bases arrows lead to membership, elimination and Hilbert "
       "functions. Below, membership leads to zeros and radicals, and elimination leads to intersections and quotients.")
COL = "accent"


@figure("a7-grob-map", size=(WIDE * 0.9, 3.0), alt=ALT)
def chapter_map(c):
    for name, (x, y, w, words) in BOX.items():
        c.rounded_rect(x - w / 2, y - HH / 2, x + w / 2, y + HH / 2, 0.1, color=COL if name == "bas" else tint(COL, 0.35),
                       width=1.0 if name == "bas" else 0.7)
        c.text((x, y), words, size="footnotesize")
    e = 0.05
    for a, b in ARROWS:
        (xa, ya, wa, _), (xb, yb, wb, _) = BOX[a], BOX[b]
        if ya == yb:
            s = 1 if xb > xa else -1
            c.arrow((xa + s * (wa / 2 + e), ya), (xb - s * (wb / 2 + e), yb), color=COL, width=0.7)
        else:
            tilt = 0.25 * max(-1, min(1, xb - xa))
            c.arrow((xa + tilt, ya - HH / 2 - e), (xb - tilt, yb + HH / 2 + e), color=COL, width=0.7)
