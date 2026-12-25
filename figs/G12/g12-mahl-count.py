"""G12, Chapter 12, fig:mahl-count.

Histograms of the number of primitive points of a random lattice in three regions of area 5: a disk around 0, a half disk
with its center at 0, and a disk that does not contain 0. Each has 20000 random lattices.

The program draws the lattices by the rule of alg:mahl-sample and checks each mean against 30/pi^2 within 4 standard
errors.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

N = 20000
RNG = np.random.default_rng(12)
R = math.sqrt(5 / math.pi)
CENTER = 1.9
REGIONS = (("a disk around $0$", R, lambda z: abs(z) < R),
           ("a half disk", R * math.sqrt(2), lambda z: (abs(z) < R * math.sqrt(2)) & (z.imag > 0)),
           ("a disk without $0$", CENTER + R, lambda z: abs(z - CENTER) < R))


def counts(big, inside):
    out = []
    x = np.sin((RNG.random(N) - 0.5) * math.pi / 3)
    y = np.sqrt(1 - x * x) / (1 - RNG.random(N))
    v = np.exp(2j * math.pi * RNG.random(N)) / np.sqrt(y)
    for a, t in zip(v, x + 1j * y):
        h = 1 / abs(a)
        n = 0
        for k in range(-int(big / h), int(big / h) + 1):
            w = big / abs(a)
            m = np.arange(math.floor(-w - k * t.real), math.ceil(w - k * t.real) + 1)
            m = m[np.gcd(m, k) == 1]
            n += int(np.count_nonzero(inside(a * (m + k * t))))
        out.append(n)
    return np.array(out)


MEAN = 30 / math.pi ** 2
DATA = [counts(big, f) for _, big, f in REGIONS]
for d in DATA:
    assert abs(d.mean() - MEAN) < 4 * d.std() / math.sqrt(N)
assert set(DATA[0] % 2) == {0}
TOP = 12
ALT = ("Three histograms. For the disk around the origin there are bars only at 2, 4 and 6, and the highest is at 2. "
       "For the half disk there are bars from 1 to 5, and for the other disk bars from 0 to 6. In both the highest "
       "bar is at 4. A dashed line at 3.04 marks the mean in each panel.")


@figure("g12-mahl-count", size=(FULL, 2.0), panels=3, alt=ALT)
def picture(*cs):
    for c, d, (name, _, _) in zip(cs, DATA, REGIONS):
        share = np.bincount(d, minlength=TOP)[:TOP] / N
        sx, sy = 0.42, 5.4
        for k in range(10):
            if share[k] > 0.001:
                c.polygon([(sx * (k - 0.4), 0), (sx * (k + 0.4), 0), (sx * (k + 0.4), sy * share[k]),
                           (sx * (k - 0.4), sy * share[k])], fill=tint("accent", 0.6), color="accent", width=0.8, layer=1)
        c.path([(-0.3, 0), (sx * 9.6, 0)], color="ink", width=0.7, layer=2)
        for k in (0, 2, 4, 6, 8):
            c.label((sx * k, 0), str(k), pos="below", gap=3, size="footnotesize")
        c.path([(sx * MEAN, 0), (sx * MEAN, sy * 0.6)], color="ink", width=1.0, dash="dashed", layer=3)
        c.caption = name
    print([round(float(d.mean()), 4) for d in DATA], [np.bincount(d)[:10] / N for d in DATA])
