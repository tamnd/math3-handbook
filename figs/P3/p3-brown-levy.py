"""P3, Chapter 13, fig:brown-levy. Lévy's construction, level by level.

numpy seed 3. Level 0 joins B(0) = 0 to B(1) = Z by a straight line. Each next level puts at each midpoint of the last
grid the mean of its two neighbours plus an independent normal correction of variance 2^-(n+2), and joins the points.
Panel n draws level n in the accent over level n - 1 in grey, for n = 0, ..., 5. The program checks that each level
keeps the values of the last one, and that the corrections at level 5 have a sample variance within a factor 3 of
2^-6.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(3)
LEVELS = [np.array([0.0, rng.standard_normal()])]
CORR = []
for n in range(5):
    old = LEVELS[-1]
    mid = (old[:-1] + old[1:]) / 2
    z = np.sqrt(2.0 ** -(n + 2)) * rng.standard_normal(len(mid))
    new = np.empty(2 * len(old) - 1)
    new[0::2], new[1::2] = old, mid + z
    LEVELS.append(new)
    CORR.append(z)
for n in range(1, 6):
    assert np.array_equal(LEVELS[n][0::2], LEVELS[n - 1])
assert 2.0 ** -6 / 3 < float(np.mean(CORR[-1] ** 2)) < 3 * 2.0 ** -6
LO = min(float(v.min()) for v in LEVELS) - 0.15
HI = max(float(v.max()) for v in LEVELS) + 0.15

ALT = ("Six panels in two rows. Panel 0 shows one straight segment from the origin. Each later panel shows a broken "
       "line with twice as many pieces in colour over the previous broken line in grey, so that the line gets "
       "rougher at each level while it keeps the old points.")


@figure("p3-brown-levy", size=(FULL, 3.2), panels=6, cols=3, share=False, aspect="auto", alt=ALT)
def levy(*pans):
    for n, pan in enumerate(pans):
        pan.axes(0, 1, LO, HI, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[], origin=(0, LO), over=0.08)
        pan.path([(0, 0), (1, 0)], color="light", width=0.4)
        v = LEVELS[n]
        t = np.linspace(0, 1, len(v))
        if n > 0:
            u = LEVELS[n - 1]
            pan.path(list(zip(np.linspace(0, 1, len(u)), u)), color="muted", width=0.5, dash="dashed")
        pan.curve(list(zip(t, v)), width=0.8)
        if n > 0:
            for x, y in zip(t[1::2], v[1::2]):
                pan.point((float(x), float(y)), color="accent", r=1.1 if n < 4 else 0.6)
        pan.caption = rf"level {n}"
