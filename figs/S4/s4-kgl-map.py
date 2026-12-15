"""S4, Chapter 10, fig:kgl-map. Kim walks from her home to the park, 1 km 200 m, and then from the park to the
library, 850 m. A dashed road goes from her home to the library past the shop: 900 m and 750 m.

Method: the three places and the shop are points; the lengths are in metres in a table, and the code checks the two
sums: 1200 + 850 = 2050 and 900 + 750 = 1650.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_kgl import FILL, LIGHT  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

P = {"home": (0.0, 0.0), "park": (2.6, 1.7), "library": (5.0, 0.3), "shop": (2.4, -0.6)}
LEGS = [("home", "park", 1200), ("park", "library", 850), ("home", "shop", 900), ("shop", "library", 750)]
assert 1200 + 850 == 2050 and 900 + 750 == 1650


def mixed(m):
    k, r = divmod(m, 1000)
    return (f"{k}\\ \\text{{km}}\\ " if k else "") + f"{r}\\ \\text{{m}}"


@figure("s4-kgl-map", size=(WIDE, 2.2), alt="A small map. From Kim's home a road goes to the park, 1 km 200 m, and on to the library, 850 m. A second road goes from her home past the shop, 900 m, and on to the library, 750 m.")
def walk_map(c):
    kid(c, "normalsize")
    for a, b, m in LEGS:
        first = m in (1200, 850)
        c.segment(P[a], P[b], color="accent" if first else "ink", width=1.6 if first else 0.9,
                  dash="solid" if first else "dashed")
        mid = ((P[a][0] + P[b][0]) / 2, (P[a][1] + P[b][1]) / 2)
        c.label(mid, mixed(m), pos="above left" if a == "home" and first else ("above right" if first else ("below" if a == "home" else "below right")),
                color="accent" if first else "ink", size="normalsize")
    for name, p in P.items():
        c.circle(p, 0.14, color="ink", width=0.8, fill=FILL if name in ("home", "library") else LIGHT)
        side = {"home": "left", "park": "above", "library": "right", "shop": "below"}[name]
        c.text(p, name, pos=side, size="normalsize", gap=7.0)
