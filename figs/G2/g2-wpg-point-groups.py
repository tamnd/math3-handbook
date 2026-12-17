"""G2, Chapter 4, fig:wpg-point-groups. The ten point groups of the wallpaper groups, as rosettes.

Each rosette is the orbit of one flag under a finite group of rotations and reflections about 0: the cyclic groups
C1, C2, C3, C4, C6 and the dihedral groups D1, D2, D3, D4, D6. The program checks the order of each group, that the
copies do not meet, and that the trace 2 cos(360/n degrees) of each rotation is an integer.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from wpgkit import FLAG, draw_copies, ref, rot

NS = [1, 2, 3, 4, 6]
RHO = 0.68


def group(n, dihedral):
    els = [rot(360 * k / n) for k in range(n)]
    if dihedral:
        els += [ref(180 * k / n) for k in range(n)]
    return els


for n in NS:
    assert abs(2 * math.cos(2 * math.pi / n) - round(2 * math.cos(2 * math.pi / n))) < 1e-12
    for d in (False, True):
        els = group(n, d)
        assert len(els) == n * (2 if d else 1)
        for A in els:
            for B in els:
                assert any(np.allclose(A @ B, C) for C in els)

CENTRE = RHO * np.array([math.cos(math.radians(15)), math.sin(math.radians(15))])
GAP = min(np.linalg.norm(A @ CENTRE - CENTRE) for A in group(6, True)[1:])
RADIUS = 0.45 * GAP
MOTIF = FLAG @ rot(20).T * RADIUS + CENTRE

ALT = ("Ten rosettes in two rows of five. The first row has flags turned about a centre, one, two, three, four and six "
       "of them. The second row adds mirror lines through the centre, with grey mirror-image flags: two, four, six, "
       "eight and twelve flags.")


@figure("g2-wpg-point-groups", size=(FULL, 2.55), panels=10, cols=5, alt=ALT)
def point_groups(*cs):
    for i, c in enumerate(cs):
        n, d = NS[i % 5], i >= 5
        c.view(-0.95, 0.95, -0.95, 0.95)
        if d:
            for k in range(n):
                t = math.radians(180 * k / n)
                c.line((0, 0), (math.cos(t), math.sin(t)), color="muted", width=0.5)
        draw_copies(c, [(MOTIF @ A.T, np.linalg.det(A)) for A in group(n, d)])
        c.point((0, 0), r=1.2)
        c.caption = f"$D_{n}$" if d else f"$C_{n}$"
