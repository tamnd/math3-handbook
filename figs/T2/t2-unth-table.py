"""T2, Chapter 7, fig:unth-table. The unit rank r1 + r2 - 1 for each signature of degree at most 4.

The program checks the signature of each field from the roots of the minimal polynomial of a generator.
"""

import numpy as np

from mhb.figlib import WIDE, figure

ROWS = [  # signature, generator field, polynomial with the leading coefficient first
    ((1, 0), r"\mathbb{Q}", (1, 0)),
    ((2, 0), r"\mathbb{Q}(\sqrt2)", (1, 0, -2)),
    ((0, 1), r"\mathbb{Q}(i)", (1, 0, 1)),
    ((3, 0), r"\mathbb{Q}(a)", (1, 1, -2, -1)),
    ((1, 1), r"\mathbb{Q}(\sqrt[3]2)", (1, 0, 0, -2)),
    ((4, 0), r"\mathbb{Q}(\sqrt2, \sqrt3)", (1, 0, -10, 0, 1)),
    ((2, 1), r"\mathbb{Q}(\sqrt[4\,]2)", (1, 0, 0, 0, -2)),
    ((0, 2), r"\mathbb{Q}(\zeta_5)", (1, 1, 1, 1, 1)),
]
for (r1, r2), _, f in ROWS:
    z = np.roots(f)
    assert sum(abs(z.imag) < 1e-9) == r1 and sum(z.imag > 1e-9) == r2 and len(f) - 1 == r1 + 2 * r2
assert [r1 + r2 - 1 for (r1, r2), _, _ in ROWS] == [0, 1, 0, 2, 1, 3, 2, 1]

ALT = ("A table with eight rows, one for each signature of degree 1 to 4. Each row has a field, one filled dot for each real "
       "embedding, one circle for each complex pair, and the rank. The ranks are 0, 1, 0, 2, 1, 3, 2 and 1.")


@figure("t2-unth-table", size=(WIDE * 0.9, 3.0), aspect="auto", alt=ALT)
def plot(c):
    heads = ((0, "degree"), (2.1, "field"), (5.2, "embeddings"), (7.8, "rank"))
    for x, w in heads:
        c.text((x, 0), w, pos="center", size="footnotesize")
    c.segment((-0.8, -0.55), (8.5, -0.55), color="ink", width=0.5)
    y, last = -0.1, 0
    for (r1, r2), name, _ in ROWS:
        n = r1 + 2 * r2
        y -= 1
        if n != last:
            if last:
                c.segment((-0.8, y + 0.5), (8.5, y + 0.5), color="light", width=0.5)
            c.label((0, y), str(n), pos="center", size="footnotesize")
        last = n
        c.label((2.1, y), name, pos="center", size="footnotesize")
        for i in range(r1 + r2):
            c.point((4.3 + 0.6 * i, y), color="accent", hollow=i >= r1, r=2.6)
        c.label((7.8, y), str(r1 + r2 - 1), pos="center", size="footnotesize")
