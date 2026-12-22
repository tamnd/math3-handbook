"""A7, Chapter 6, fig:nlst-map. The main results of the chapter, and which of them is used to prove which.

An arrow means that the first result is used in the proof of the second. The program checks that the arrows have no cycle,
and that Zariski's lemma and Noether normalization are the results with no arrow into them.
"""

from mhb.figlib import FULL, figure, tint

BOX = {"zar": (0.0, 1.3, "Zariski's lemma"), "nor": (0.0, 0.0, "Noether normalization"),
       "weak": (4.0, 2.6, "weak Nullstellensatz"), "jac": (4.0, 1.3, "Jacobson rings"),
       "dim": (4.0, 0.0, "dimension"), "str": (8.0, 2.6, "strong Nullstellensatz"),
       "res": (8.0, 1.3, "finite residue fields"), "cat": (8.0, 0.0, "chains of primes")}
EDGES = [("zar", "weak"), ("zar", "jac"), ("zar", "dim"), ("nor", "dim"), ("weak", "str"), ("jac", "res"),
         ("dim", "cat")]
assert {b for b in BOX} - {t for _, t in EDGES} == {"zar", "nor"}
done, left = set(), list(EDGES)
while left:   # peel off the results whose sources are proved
    ready = [b for b in BOX if b not in done and all(t != b or s in done for s, t in left)]
    assert ready
    done |= set(ready)
    left = [(s, t) for s, t in left if s not in done or t not in done]

ALT = ("Eight boxes in three columns. Left: Zariski's lemma, shaded, and below it Noether normalization. Arrows lead from "
       "Zariski's lemma to the weak Nullstellensatz, to Jacobson rings and to dimension, and from Noether "
       "normalization to dimension. Further arrows lead from the weak to the strong Nullstellensatz, from Jacobson "
       "rings to finite residue fields, and from dimension to chains of primes.")

COL = "accent"
W, H = 1.42, 0.36


@figure("a7-nlst-map", size=(FULL, 2.0), alt=ALT)
def chapter_map(c):
    for key, (x, y, words) in BOX.items():
        if key == "zar":
            c.polygon([(x - W, y - H), (x + W, y - H), (x + W, y + H), (x - W, y + H)], fill=tint(COL, 0.85), color=COL,
                      width=1.0)
        else:
            c.rounded_rect(x - W, y - H, x + W, y + H, 0.12, color=tint(COL, 0.45), width=0.7)
        c.text((x, y), words, pos="center", size="footnotesize")
    for s, t in EDGES:
        (x0, y0, _), (x1, y1, _) = BOX[s], BOX[t]
        lift = 0.18 * ((y1 > y0) - (y1 < y0))
        c.arrow((x0 + W + 0.06, y0 + lift), (x1 - W - 0.06, y1 - lift), color="ink", width=0.7)
