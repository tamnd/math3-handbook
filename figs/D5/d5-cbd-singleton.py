"""D5, Chapter 4, fig:cbd-singleton. Deleting d - 1 coordinates keeps the codewords distinct.

The nine words of the tetracode [4, 2, 3]_3 with the generator rows 1011 and 0112 (ex:lcod-first). The program checks
the minimum distance 3, and that the first two coordinates of the nine words are the nine pairs over F_3, each once.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

G = [(1, 0, 1, 1), (0, 1, 1, 2)]
WORDS = [tuple((a * x + b * y) % 3 for x, y in zip(*G)) for a, b in product(range(3), repeat=2)]
assert min(sum(x != y for x, y in zip(u, v)) for i, u in enumerate(WORDS) for v in WORDS[:i]) == 3
assert len({w[:2] for w in WORDS}) == 9 == 3 ** (4 - 3 + 1)

ALT = ("Nine codewords of length 4 over the digits 0, 1, 2, each a column of four cells. The two upper cells of each "
       "column are tinted and marked as kept, and they show the nine pairs 00, 01, 02, 10, 11, 12, 20, 21, 22. The two "
       "lower cells are gray and marked as deleted.")


@figure("d5-cbd-singleton", size=(FULL, 1.75), alt=ALT)
def singleton(c):
    for j, w in enumerate(WORDS):
        x = 1.35 * j
        for i, a in enumerate(w):
            y = -i - (0.35 if i >= 2 else 0)
            kept = i < 2
            c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="muted", width=0.5,
                      fill=tint("accent", 0.72) if kept else tint("muted", 0.85))
            c.label((x + 0.5, y + 0.5), str(a), pos="center", size="footnotesize", gap=0,
                    color="ink" if kept else "muted")
    c.text((-0.3, 0), "kept", pos="left", size="footnotesize")
    c.text((-0.3, -2.35), "deleted", pos="left", size="footnotesize", color="muted")
