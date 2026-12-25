"""P4, Chapter 11, fig:bpth-opening. A simulated path with 2^20 steps in windows of the lengths 1, 2^-6 and 2^-12.

The last window starts at the time with the largest increment over 2^-12. The program checks the increment 4.55 of the
caption, in units of the square root of the length, and that each window lies in the one before.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _bpth import thin, walk

PATH = walk(4, 20)
N = 2 ** 20
W = 2 ** 8
FAST = int(np.argmax(np.abs(PATH[W:] - PATH[:-W])))
assert abs((PATH[FAST + W] - PATH[FAST]) * 2 ** 6 - 4.55) < 5e-3
MID = FAST - 9 * 2 ** 10
STARTS = [(0, N), (MID, 2 ** 14), (FAST, W)]
assert 0 <= MID and MID <= FAST and FAST + W <= MID + 2 ** 14
CUTS = [(PATH[a:a + w + 1] - PATH[a]) / np.sqrt(w / N) for a, w in STARTS]
assert all(-1.6 < x.min() and x.max() < 5 for x in CUTS) and CUTS[2].max() > 4.5
assert CUTS[0].max() < 1.2 and CUTS[1].max() < 3 and CUTS[0].min() > -0.6

ALT = ("Three panels with ragged curves on the same axes, from the position 0 to 1 and the heights -1 to 5. The curves of "
       "the first two panels stay below 3. A narrow grey band in each of them marks the next window. In the third panel "
       "the curve climbs from 0 to about 4.5.")


@figure("p4-bpth-opening", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def opening(*panels):
    for i, (c, x) in enumerate(zip(panels, CUTS)):
        c.axes(0, 1, -1, 5, xlabel="u", ylabel="", xticks=[0.5, 1], yticks=[0, 2, 4], over=0.13, origin=(0, -1), zero="")
        c.path([(0, 0), (1, 0)], color="muted", width=0.3)
        if i < 2:
            (a, w), (a2, w2) = STARTS[i], STARTS[i + 1]
            lo, hi = (a2 - a) / w, (a2 - a + w2) / w
            c.polygon([(lo, -1), (hi, -1), (hi, 5), (lo, 5)], fill="light", color="light", width=0.3)
        c.curve(thin(np.linspace(0, 1, len(x)), x, 330), color="series1", width=0.5)
        c.caption = "length $" + ("1", "2^{-6}", "2^{-12}")[i] + "$"
