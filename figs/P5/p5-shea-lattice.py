"""P5, Chapter 3, fig:shea-lattice. Two sets S and T with their union and intersection and the four entropies.

The law is uniform on the words 000, 001, 011 and 111. The program computes the entropies and checks submodularity.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

WORDS = ["000", "001", "011", "111"]


def entropy(s):
    parts = ["".join(w[i - 1] for i in s) for w in WORDS]
    p = np.array([parts.count(v) for v in set(parts)]) / len(WORDS)
    return float(-(p * np.log2(p)).sum())


S, T, UNION, MEET = entropy((1, 2)), entropy((1, 3)), entropy((1, 2, 3)), entropy((1,))
assert np.allclose([S, T, UNION, MEET], [1.5, 1.5, 2, 0.811], atol=5e-4)
assert S + T >= UNION + MEET

ALT = ("Four boxes in the form of a diamond. The top box is the union {1, 2, 3} with the entropy 2. The two boxes in "
       "the middle are S = {1, 2} and T = {1, 3}, each with the entropy 1.5. The bottom box is the intersection {1} "
       "with the entropy 0.811. Lines join each middle box to the top and to the bottom.")


@figure("p5-shea-lattice", size=(0.8 * FULL, 2.6), aspect="auto", alt=ALT)
def lattice(c):
    places = {"top": (0, 2), "left": (-1.4, 1), "right": (1.4, 1), "low": (0, 0)}
    for a in ("left", "right"):
        for b in ("top", "low"):
            c.segment(places[a], places[b], color="ink", width=0.8)
    for key, name, value, k in (("top", "S \\cup T = \\{1, 2, 3\\}", "2", 0.93), ("left", "S = \\{1, 2\\}", "1.5", 0.7),
                                ("right", "T = \\{1, 3\\}", "1.5", 0.7), ("low", "S \\cap T = \\{1\\}", "0.811", 0.93)):
        x, y = places[key]
        c.polygon([(x - 0.95, y - 0.3), (x + 0.95, y - 0.3), (x + 0.95, y + 0.3), (x - 0.95, y + 0.3)],
                  fill=tint("accent", k), color="ink", width=0.7)
        c.label((x, y + 0.13), name, pos="center", size="footnotesize")
        c.label((x, y - 0.14), "H = " + value, pos="center", size="footnotesize")
