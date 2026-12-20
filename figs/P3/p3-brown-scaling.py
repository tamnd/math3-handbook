"""P3, Chapter 13, fig:brown-scaling. Brownian scaling: a path and its rescaled copy.

numpy seed 4. A path B on [0, 1] from Lévy's construction at level 16. Panel (a) draws B at mesh 2^-10 and shades the
window [0, 1/16]. Panel (b) draws the rescaled copy 4 B(t/16) for t in [0, 1], the piece in the window stretched 16
times in time and 4 times in space, at the same mesh. The program checks that the sum of squared increments of each
drawn path at mesh 2^-10 is within 0.15 of 1, as it is for any Brownian path on [0, 1].
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(4)


def levy(level):
    m = 2 ** level
    b = np.zeros(m + 1)
    b[m] = rng.standard_normal()
    gap = m
    for n in range(level):
        mids = np.arange(gap // 2, m, gap)
        b[mids] = (b[mids - gap // 2] + b[mids + gap // 2]) / 2 + np.sqrt(2.0 ** -(n + 2)) * rng.standard_normal(
            len(mids))
        gap //= 2
    return b


B = levy(16)
A = B[::64]
C = 4 * B[: 4097 : 4]
T = np.linspace(0, 1, 1025)
for p in (A, C):
    assert abs(float(np.sum(np.diff(p) ** 2)) - 1) < 0.15

ALT = ("Two panels. (a) A rough path on the unit interval with a narrow shaded strip at the left end. (b) The part of "
       "the path in the strip, stretched to the whole interval and enlarged four times in height; it is as rough as "
       "the whole path in panel (a).")
LO = min(float(A.min()), float(C.min())) - 0.2
HI = max(1.1, float(A.max()), float(C.max())) + 0.2


@figure("p3-brown-scaling", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def scaling(a, b):
    a.axes(0, 1, LO, HI, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], origin=(0, LO), over=0.15)
    a.path([(0, 0), (1, 0)], color="light", width=0.4)
    a.region([(0, LO), (1 / 16, LO), (1 / 16, HI), (0, HI)], k=0.8)
    a.curve(list(zip(T, A)), width=0.5)
    a.caption = r"$B_t$ on $[0,1]$"
    b.axes(0, 1, LO, HI, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], origin=(0, LO), over=0.15)
    b.path([(0, 0), (1, 0)], color="light", width=0.4)
    b.curve(list(zip(T, C)), width=0.5)
    b.caption = r"$4 B_{t/16}$ on $[0,1]$"
