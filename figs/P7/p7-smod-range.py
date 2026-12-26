"""P7, Chapter 1, fig:smod-range. The likelihood function of the uniform laws on (theta - 1/2, theta + 1/2).

Two samples of size 5 have the midrange 0 and the ranges 0.3 and 0.8. The likelihood is 1 for theta between
max - 1/2 and min + 1/2. The program checks the ends +-0.35 and +-0.1.
"""

import numpy as np

from mhb.figlib import FULL, figure

SAMPLES = [(-0.15, -0.09, 0.02, 0.06, 0.15), (-0.40, -0.23, -0.05, 0.27, 0.40)]
ENDS = []
for s, r, w in zip(SAMPLES, (0.3, 0.8), (0.35, 0.1)):
    assert abs(max(s) + min(s)) < 1e-12 and abs(max(s) - min(s) - r) < 1e-12
    ends = (max(s) - 0.5, min(s) + 0.5)
    assert np.allclose(ends, (-w, w))
    for t in np.linspace(-0.7, 0.7, 281):
        like = all(t - 0.5 < x < t + 0.5 for x in s)
        assert like == (ends[0] < t < ends[1]) or min(abs(t - e) for e in ends) < 1e-9
    ENDS.append(ends)

ALT = ("Two graphs of a function that is 1 on an interval about 0 and 0 elsewhere, with five ticks for the sample on the axis. (a) The "
       "ticks lie between -0.15 and 0.15, and the interval goes from -0.35 to 0.35. (b) The ticks lie between -0.4 and 0.4, and "
       "the interval goes from -0.1 to 0.1.")


@figure("p7-smod-range", size=(0.85 * FULL, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def ranges(a, b):
    for p, s, (u, v) in zip((a, b), SAMPLES, ENDS):
        p.view(-0.66, 0.72, -0.3, 1.3)
        p.arrow((-0.62, 0), (0.7, 0), color="ink", width=0.5)
        p.label((0.68, 0), "\\theta", pos="above", size="footnotesize")
        p.region([(u, 0), (v, 0), (v, 1), (u, 1)], color="accent")
        p.segment((u, 1), (v, 1), color="accent", width=1.6)
        p.segment((-0.6, 0), (u, 0), color="accent", width=1.6)
        p.segment((v, 0), (0.6, 0), color="accent", width=1.6)
        for e in (u, v):
            p.segment((e, 0), (e, 1), color="accent", width=0.5, dash="dashed")
        for x in s:
            p.segment((x, -0.09), (x, 0.09), color="ink", width=1.1)
        p.label((u, -0.08), f"{u:.2g}".rstrip("0"), pos="below", size="footnotesize")
        p.label((v, -0.08), f"{v:.2g}".rstrip("0"), pos="below", size="footnotesize")
        p.label((v, 1), "1", pos="right", size="footnotesize")
    a.caption, b.caption = "range 0.3", "range 0.8"
