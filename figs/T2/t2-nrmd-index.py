"""T2, Chapter 2, fig:nrmd-index. The order Z[3i] in Z[i] and its two other cosets.

The program checks that every drawn point lies in exactly one of the cosets 0, i, 2i of Z[3i], and that the
discriminants of the bases 1, i and 1, 3i are -4 and -36, with the ratio 3^2.
"""

from mhb.figlib import figure

XS, YS = range(-2, 4), range(-1, 5)
COSET = {(x, y): [k for k in range(3) if (y - k) % 3 == 0] for x in XS for y in YS}
assert all(len(k) == 1 for k in COSET.values())
DISC = [-4 * k * k for k in (1, 3)]   # the traces of 1, ki, (ki)^2 are 2, 0, -2k^2
assert DISC == [-4, -36] and DISC[1] == 3 ** 2 * DISC[0]

ALT = ("Six rows of six points. The rows at height 0 and 3 are full points, those at 1 and 4 hollow points, those at "
       "-1 and 2 squares. A box one unit wide and three units high stands on the origin; its lowest third is shaded.")


@figure("t2-nrmd-index", size=(3.2, 2.9), alt=ALT)
def plot(c):
    c.view(-2.6, 3.6, -1.4, 4.4)
    c.segment((-2.5, 0), (3.5, 0), color="muted", width=0.4)
    c.segment((0, -1.4), (0, 4.4), color="muted", width=0.4)
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.7)
    c.path([(0, 0), (1, 0), (1, 3), (0, 3)], closed=True, color="accent", width=1.1)
    c.segment((0, 1), (1, 1), color="accent", width=0.8)
    s = 0.075
    for (x, y), (k,) in COSET.items():
        if k == 2:
            c.path([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], closed=True, color="accent",
                   fill="accent", width=0.4, layer=3)
        else:
            c.point((x, y), color="accent", hollow=k == 1, r=2.0)
    for p, lab, pos in (((0, 0), "0", "below left"), ((1, 0), "1", "below right"), ((0, 1), "i", "above left"),
                        ((0, 2), "2i", "above left"), ((0, 3), "3i", "above left")):
        c.label(p, lab, pos=pos, size="footnotesize")
