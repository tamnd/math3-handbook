"""D14, Chapter 11, fig:pcpg-spread. One error in 400 places, and errors at 100 of 400 places, with the same ten questions.

The places of the errors and of the questions come from a random number generator with a fixed seed.
"""

import random

from mhb.figlib import FULL, figure

N = 20
rng = random.Random(7)
cells = [(i, j) for i in range(N) for j in range(N)]
LOOK = sorted(rng.sample(cells, 10))
ONE = [rng.choice([c for c in cells if c not in LOOK])]
MANY = sorted(rng.sample(cells, len(cells) // 4))
HITS = [c for c in LOOK if c in MANY]
assert len(MANY) == 100 and len(LOOK) == 10
assert not [c for c in LOOK if c in ONE]
assert len(HITS) == 3

ALT = ("Two squares side by side, each divided into 20 times 20 cells by light grey lines. Dark cells are errors. Left square, with the title one error: a single cell is dark. "
       "Right square, with the title errors at a quarter of the places: 100 cells are dark, spread over the whole square. "
       "Ten coloured rings mark the places that the reader looks at. They are at the same places in both squares. "
       "On the left no ring is around a dark cell. On the right three rings are around dark cells.")


@figure("d14-pcpg-spread", size=(FULL, 2.35), alt=ALT)
def draw(c):
    for x0, title, bad in ((0.0, "one error", ONE), (28.0, "errors at a quarter of the places", MANY)):
        for k in range(N + 1):
            c.segment((x0 + k, 0), (x0 + k, N), color="light", width=0.4)
            c.segment((x0, k), (x0 + N, k), color="light", width=0.4)
        for i, j in bad:
            c.polygon([(x0 + i, j), (x0 + i + 1, j), (x0 + i + 1, j + 1), (x0 + i, j + 1)], color=None, fill="ink")
        for i, j in LOOK:
            c.circle((x0 + i + 0.5, j + 0.5), 0.74, color="accent", width=1.4)
        c.text((x0 + N / 2, N + 1.3), title, size="small")
    c.view(-0.6, 48.6, -0.6, N + 2.2)
