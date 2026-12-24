"""P8, Chapter 12, fig:gnc-deviation. The process R_x = |Ax| - sqrt(m) |x| on a circle, for matrices of random signs.

For x = cos(u) e_1 + sin(u) e_2 only the first two columns of A count. The program draws four pairs of columns with a
fixed seed for m = 20 and for m = 2,000. It checks that R_x is 0 at the multiples of pi/2 and that all values are
below 2.5 in both cases.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(175)
U = np.linspace(0, 2 * math.pi, 161)
CIRCLE = np.stack([np.cos(U), np.sin(U)])


def paths(m):
    out = [np.linalg.norm(rng.choice([-1.0, 1.0], (m, 2)) @ CIRCLE, axis=0) - math.sqrt(m) for _ in range(4)]
    for r in out:
        assert np.allclose(r[::40], 0) and np.abs(r).max() < 2.5
    return out


DATA = {20: paths(20), 2000: paths(2000)}
for rs in DATA.values():
    peaks = sorted(float(r[20]) for r in rs)
    assert min(q - p for p, q in zip(peaks, peaks[1:])) > 0.2
SIZE = {m: max(float(np.abs(r).max()) for r in rs) for m, rs in DATA.items()}
assert 0.5 < SIZE[20] / SIZE[2000] < 2

ALT = ("Two panels with four waves each over the angles from 0 to 2 pi. All waves are 0 at the multiples of pi/2. Their "
       "heights are different, but not larger for 2,000 rows than for 20 rows.")


@figure("p8-gnc-deviation", size=(FULL, 1.85), panels=2, aspect="auto", alt=ALT)
def deviation(*panels):
    top = 1.1 * max(SIZE.values())
    for c, (m, rs) in zip(panels, DATA.items()):
        c.axes(0, 2 * math.pi, -top, top, xlabel="\\theta", ylabel="", xticks=[math.pi, 2 * math.pi],
               xticklabels=["\\pi", "2\\pi"], yticks=[-1, 0, 1], origin=(0, -top), over=0.7,
               zero="0")
        c.segment((0, 0), (2 * math.pi, 0), color="muted", width=0.4)
        for r, colour in zip(rs, ("accent", "ink", "muted", "accent")):
            c.curve([(float(u), float(v)) for u, v in zip(U, r)], color=colour, width=0.9)
        c.caption = f"$m = {m}$" if m < 1000 else "$m = 2{,}000$"
