"""D15, Chapter 3, fig:hash-bloom. A Bloom filter with m = 16 bits and k = 3 hash values per key. The keys a, b, c set
the bits {1, 5, 12}, {3, 5, 9} and {7, 12, 14}. The query w reads the bits {3, 7, 14}, which are all set, so the filter
says yes although w is not a key: a false positive. The query v reads {2, 9, 12} and finds bit 2 at zero, so the
filter says no.

The program checks the set bits and both answers.
"""

from mhb.figlib import figure, style, tint

M = 16
KEYS = {"a": (1, 5, 12), "b": (3, 5, 9), "c": (7, 12, 14)}
QUERIES = {"w": (3, 7, 14), "v": (2, 9, 12)}
SET = set().union(*KEYS.values())
assert sorted(SET) == [1, 3, 5, 7, 9, 12, 14]
assert all(b in SET for b in QUERIES["w"]) and not all(b in SET for b in QUERIES["v"])

ALT = ("A row of 16 bits numbered 0 to 15. Bits 1, 3, 5, 7, 9, 12 and 14 hold 1 and are shaded; the others hold 0. "
       "Above the row, the keys a, b and c each send three solid arrows down to their bits: a to 1, 5 and 12, b to 3, "
       "5 and 9, c to 7, 12 and 14. Below the row, the query w sends three dashed arrows up to bits 3, 7 and 14, all "
       "shaded, and the query v sends dashed arrows to bits 2, 9 and 12, where bit 2 is white.")


@figure("d15-hash-bloom", size=(4.25, 2.0), aspect="equal", alt=ALT)
def draw(c):
    for i in range(M):
        b = 1 if i in SET else 0
        c.polygon([(i, 0), (i + 1, 0), (i + 1, 1), (i, 1)], fill=tint("series1", 0.75) if b else None, color="ink",
                  width=style.AXIS)
        c.label((i + 0.5, 0.5), str(b), pos="center", size="scriptsize")
        c.label((i + 0.5, 0), str(i), pos="below", size="scriptsize", gap=1.2)
    for j, (k, bits) in enumerate(KEYS.items()):
        p = (2.5 + 5.5 * j, 3.6)
        c.label(p, k, pos="above", size="footnotesize", gap=0.5)
        for b in bits:
            c.arrow(p, (b + 0.5, 1.05), color="ink", width=style.CTRL)
    for j, (k, bits) in enumerate(QUERIES.items()):
        p = (5.0 + 6.0 * j, -2.6)
        c.label(p, k, pos="below", size="footnotesize", gap=0.5)
        for b in bits:
            c.arrow(p, (b + 0.5, -0.75), color="series2", width=style.CTRL, dash="dashed")
