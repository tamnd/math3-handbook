"""N20, Chapter 10, fig:vrfd-zigzag. Three zigzags with the slopes 1 and -1 and their limit as a varifold.

The program checks that each zigzag has the length sqrt(2) and that its height is 1/(2k).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def zigzag(k):
    x = np.linspace(0, 1, 2 * k + 1)
    return np.stack([x, np.where(np.arange(2 * k + 1) % 2 == 1, 1 / (2 * k), 0)], axis=1)


for k in (2, 4, 8):
    d = np.diff(zigzag(k), axis=0)
    assert np.allclose(np.abs(d[:, 1] / d[:, 0]), 1) and math.isclose(np.linalg.norm(d, axis=1).sum(), math.sqrt(2))
ALT = ("Four pictures over the same segment. The first three show a zigzag line with 2, 4 and 8 teeth. All its sides rise or fall at "
       "45 degrees, and the teeth get smaller. In the last picture the segment itself is drawn, and at seven of its points there "
       "is a small cross of two strokes at 45 degrees up and down.")


@figure("n20-vrfd-zigzag", size=(FULL * 0.9, 2.7), panels=4, cols=2, share=True, alt=ALT)
def draw(*cs):
    for c, k in zip(cs, (2, 4, 8)):
        c.view(-0.03, 1.03, -0.06, 0.28)
        c.segment((0, 0), (1, 0), color="muted", width=0.5, dash="dashed")
        c.path(zigzag(k), color="accent", width=1.3)
        c.caption = f"$k = {k}$"
    c = cs[3]
    c.view(-0.03, 1.03, -0.13, 0.21)
    c.segment((0, 0), (1, 0), color="muted", width=0.8)
    for x in np.linspace(0.08, 0.92, 7):
        for s in (1, -1):
            c.segment((x - 0.04, -0.04 * s), (x + 0.04, 0.04 * s), color="accent", width=1.2)
    c.caption = "the limit"
