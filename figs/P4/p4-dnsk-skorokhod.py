"""P4, Chapter 13, fig:dnsk-skorokhod. Brownian paths up to their exit from an interval with random ends.

Seed 4, mesh 1/2000. Panel a: three exits from (-1, 2). Panel b: three pairs (U, V) with the density v - u on
[-1, 0] x [0, 1], drawn by rejection, each with a path up to its exit.
"""

import numpy as np
from _dnsk import exit_path, thin

from mhb.figlib import FULL, figure

H = 1 / 2000
rng = np.random.default_rng(4)
FIRST = [exit_path(rng, -1.0, 2.0, H) for _ in range(3)]
PAIRS = []
while len(PAIRS) < 3:
    u, v, r = rng.random(3)
    if 2 * r < u + v:
        PAIRS.append((-float(u), float(v)))
SECOND = [exit_path(rng, u, v, H) for u, v in PAIRS]
if __name__ == "__main__":
    print([(len(p) * H, p[-1]) for p in FIRST], [(len(p) * H, p[-1], q) for p, q in zip(SECOND, PAIRS)])

ALT = ("Two panels of ragged paths that start at 0. In panel a horizontal lines are at -1 and 2. Three paths end with "
       "a dot on one of the lines. In panel b each of three paths has its own pair of horizontal lines in its own "
       "colour, one above 0 and one below 0, and ends with a dot on one of them.")


@figure("p4-dnsk-skorokhod", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    ta = max(len(p) for p in FIRST) * H * 1.05
    tb = max(len(p) for p in SECOND) * H * 1.08
    a.axes(0, ta, -1.2, 2.2, xlabel="t", ylabel="", xticks=[1], yticks=[-1, 2], over=0.08 * ta, zero="", halo=True)
    for y in (-1, 2):
        a.path([(0, y), (ta, y)], color="ink", width=0.8)
    b.axes(0, tb, -1.1, 1.1, xlabel="t", ylabel="", xticks=[0.2], yticks=[-1, 1], over=0.08 * tb, zero="", halo=True)
    for c, paths in ((a, FIRST), (b, SECOND)):
        for i, p in enumerate(paths, start=1):
            end = (len(p) - 1) * H
            if c is b:
                for y in PAIRS[i - 1]:
                    c.path([(0, y), (end, y)], color=f"series{i}", width=0.8, dash="dashed")
            c.curve(thin(H * np.arange(len(p)), p, max(30, len(p) // 12)), color=f"series{i}", width=0.5)
        for i, p in enumerate(paths, start=1):
            c.point(((len(p) - 1) * H, float(p[-1])), color=f"series{i}", r=2.0)
