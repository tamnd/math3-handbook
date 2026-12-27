"""P7, Chapter 9, fig:mltp-two-groups. The two-groups model with 95 percent N(0, 1) and 5 percent N(3, 1). (a) The weighted
densities 0.95 f_0 and 0.05 f_1, with the areas to the right of z = 2.6826. (b) The tail rate and the local rate at z.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI, MU = 0.95, 3.0


def tail(x):
    return 0.5 * math.erfc(x / math.sqrt(2))


def phi(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def f0(z):
    return PI * phi(z)


def f1(z):
    return (1 - PI) * phi(z - MU)


def tail_rate(z):
    return PI * tail(z) / (PI * tail(z) + (1 - PI) * tail(z - MU))


def local_rate(z):
    return f0(z) / (f0(z) + f1(z))


lo, hi = 0.0, 6.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if tail_rate(mid) > 0.1 else (lo, mid)
Z = lo
assert abs(Z - 2.6826) < 5e-5 and abs(local_rate(Z) - 0.354) < 5e-4

ALT = ("(a) A steeply falling curve and a low hill with its top 0.020 at z = 3. They cross near z = 2.5. To the right of 2.6826 the area "
       "under the hill is tinted light and the much smaller area under the falling curve is tinted dark. (b) Two falling curves. "
       "At z = 2.6826 the lower one has the height 0.1 and the upper one 0.354.")


@figure("p7-mltp-two-groups", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def groups(a, b):
    right = [float(v) for v in np.linspace(Z, 6, 60)]
    a.region([(Z, 0)] + [(v, f1(v)) for v in right] + [(6, 0)], k=0.8)
    a.region([(Z, 0)] + [(v, f0(v)) for v in right] + [(6, 0)], color="ink", k=0.5)
    a.axes(1.8, 6, 0, 0.08, xlabel="z", ylabel="", xticks=[2, 3, 4, 5], yticks=[0.02, 0.04, 0.06, 0.08], origin=(1.8, 0), over=0.0, zero="")
    grid = [float(v) for v in np.linspace(1.8, 6, 120)]
    a.curve([(v, f0(v)) for v in grid if f0(v) <= 0.08], color="ink", width=0.9)
    a.curve([(v, f1(v)) for v in grid])
    a.helper((Z, 0), (Z, f1(Z)))
    a.label((2.12, 0.045), "0.95 f_0", pos="right", size="footnotesize")
    a.label((3.9, f1(3.9)), "0.05 f_1", pos="above right", color="accent", size="footnotesize")
    a.caption = "two weighted densities"
    b.axes(1, 5, 0, 1, xlabel="z", ylabel="", xticks=[2, 3, 4], yticks=[0.1, 0.354, 1], origin=(1, 0), over=0.0, zero="")
    grid = [float(v) for v in np.linspace(1, 5, 120)]
    b.curve([(v, tail_rate(v)) for v in grid], color="ink", width=0.9)
    b.curve([(v, local_rate(v)) for v in grid])
    for y in (tail_rate(Z), local_rate(Z)):
        b.helper((1, y), (Z, y))
        b.point((Z, y), r=1.6)
    b.helper((Z, 0), (Z, local_rate(Z)))
    b.label((2.3, local_rate(2.3) + 0.02), "\\ell(z)", pos="above right", color="accent", size="footnotesize")
    b.label((1.72, 0.32), "Q(z)", pos="below left", size="footnotesize")
    b.caption = "tail rate and local rate"
