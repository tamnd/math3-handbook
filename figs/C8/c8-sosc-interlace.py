"""C8, Chapter 4, fig:sosc-interlace. One constraint on the chain of five masses.

Middle row: the five frequencies of the full chain. Upper row: the first mass held, a chain of four. Lower row: the
middle mass held, two chains of two with the frequencies 1, 1, sqrt 3, sqrt 3. The constrained systems are computed by
restricting the matrices. The program asserts the numbers, strict interlacing in the upper row, and the interlacing with
equalities at the modes 2 and 4 in the lower row.
"""

import numpy as np
from sosckit import chain, modes

from mhb.figlib import figure, style

T, U = chain(5)


def held(i):
    keep = [j for j in range(5) if j != i]
    return np.sqrt(modes(T[np.ix_(keep, keep)], U[np.ix_(keep, keep)])[0])


FULL = np.sqrt(modes(T, U)[0])
END, MID = held(0), held(2)
assert np.max(np.abs(FULL - [0.517638, 1, 1.414214, 1.732051, 1.931852])) < 5e-7
assert np.max(np.abs(END - [0.618034, 1.175571, 1.618034, 1.902113])) < 5e-7
assert np.max(np.abs(MID - [1, 1, 3**0.5, 3**0.5])) < 1e-12
assert np.all(FULL[:-1] + 1e-3 < END) and np.all(END + 1e-3 < FULL[1:])
assert np.all(FULL[:-1] <= MID + 1e-12) and np.all(MID <= FULL[1:] + 1e-12)

ALT = ("Three rows of dots over a frequency axis from 0.4 to 2. The middle row has five dots, with dashed lines up and "
       "down. The upper row has four dots, one between each two neighboring lines. The lower row has two double dots, "
       "on the second and on the fourth line.")
ROWS = (1.6, 0.8, 0.0)


@figure("c8-sosc-interlace", size=(5.1, 2.1), aspect="auto", alt=ALT)
def interlace(c):
    c.view(-0.12, 2.13, -0.95, 2.05)
    for x in FULL:
        c.segment((x, -0.45), (x, 1.95), color="muted", width=style.CTRL, dash="dashed")
    c.path([(0.4, -0.45), (2.08, -0.45)], color="ink", width=style.AXIS, arrow="->")
    c.label((2.08, -0.45), r"\nu", pos="right", gap=2)
    for x in (0.5, 1, 1.5, 2):
        c.tick((x, -0.45))
        c.label((x, -0.45), f"{x:g}", pos="below", gap=3, size="footnotesize")
    for y, name in zip(ROWS, ("first mass held", "full chain", "middle mass held")):
        c.text((0.36, y), name, pos="left", size="footnotesize")
    for x in END:
        c.point((x, ROWS[0]), color="accent", r=3.0)
    for x in FULL:
        c.point((x, ROWS[1]), color="ink", r=3.0)
    for x in MID[::2]:
        c.point((x, ROWS[2]), color="accent", r=5.2, hollow=True)
        c.point((x, ROWS[2]), color="accent", r=3.0)
