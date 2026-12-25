"""T2, Chapter 1, fig:nfld-roots-of-unity. The integers of Q(i), Q(sqrt(-3)) and Q(sqrt(-2)) on the unit circle.

The program lists the integers of norm 1 with integers and checks that there are 4, 6 and 2, and that each is a root
of unity: its 12th power is 1.
"""

import math

from mhb.figlib import FULL, figure

M = 2.1
DATA = []
for d, w in ((-1, 4), (-3, 6), (-2, 2)):
    pts = []
    for x in range(-6, 7):                       # the number (x + y sqrt d)/2
        for y in range(-6, 7):
            if (x % 2, y % 2) == (0, 0) or (d % 4 == 1 and (x - y) % 2 == 0):
                assert (x * x - d * y * y) % 4 == 0
                p = (x / 2, y * math.sqrt(-d) / 2)
                if max(abs(p[0]), abs(p[1])) <= M:
                    pts.append((p, x * x - d * y * y == 4))
    units = [complex(*p) for p, u in pts if u]
    assert len(units) == w and all(abs(z ** 12 - 1) < 1e-9 for z in units)
    DATA.append((pts, d, w))

ALT = ("Three panels, each with the lattice of integers of a field and the unit circle. In Q(i) four lattice points lie "
       "on the circle, at 1, i, -1 and -i. In Q(sqrt(-3)) six points lie on it, the corners of a regular hexagon. In "
       "Q(sqrt(-2)) only 1 and -1 lie on it.")


@figure("t2-nfld-roots-of-unity", size=(FULL, 2.1), panels=3, alt=ALT)
def plot(*cs):
    for c, (pts, d, w) in zip(cs, DATA):
        c.segment((-M - 0.1, 0), (M + 0.1, 0), color="muted", width=0.4)
        c.segment((0, -M - 0.1), (0, M + 0.1), color="muted", width=0.4)
        c.circle((0, 0), 1, color="muted", width=0.6)
        for p, unit in pts:
            c.point(p, color="accent" if unit else "ink", r=2.3 if unit else 1.4)
        c.caption = (r"$\mathbb{Q}(i)$" if d == -1 else rf"$\mathbb{{Q}}(\sqrt{{{d}}})$") + rf", $w_K = {w}$"
