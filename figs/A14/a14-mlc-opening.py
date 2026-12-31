"""A14, Chapter 8, fig:mlc-opening. Two congruences of the chain 3 = {0 < 1 < 2}, theta = {0, 1}{2} and
phi = {0}{1, 2}, drawn as partitions, and the path 0 theta 1 phi 2. Checked: both partitions respect min and max,
(0, 2) is in theta o phi, and no b gives 0 phi b theta 2."""

from mhb.figlib import figure

THETA = [0, 0, 1]
PHI = [0, 1, 1]


def respects(cls):
    return all(cls[min(a, c)] == cls[min(b, d)] and cls[max(a, c)] == cls[max(b, d)]
               for a in range(3) for b in range(3) for c in range(3) for d in range(3)
               if cls[a] == cls[b] and cls[c] == cls[d])


assert respects(THETA) and respects(PHI)
assert THETA[0] == THETA[1] and PHI[1] == PHI[2]
assert not any(PHI[0] == PHI[b] and THETA[b] == THETA[2] for b in range(3))

ALT = ("Three panels, each with the points 0, 1 and 2 in a row. Left: the classes of theta, an oval around 0 and 1 "
       "and an oval around 2. Middle: the classes of phi, an oval around 0 and an oval around 1 and 2. Right: an "
       "arrow from 0 to 1 marked theta and an arrow from 1 to 2 marked phi.")


def row(c):
    for k in range(3):
        c.point((k, 0), label=str(k), pos="below", r=1.8)


@figure("a14-mlc-opening", size=(5.3, 1.0), panels=3, cols=3, alt=ALT)
def opening(c1, c2, c3):
    for c, cls, name, color in ((c1, THETA, r"\theta", "series1"), (c2, PHI, r"\varphi", "series2")):
        row(c)
        for v in set(cls):
            ks = [k for k in range(3) if cls[k] == v]
            c.rounded_rect(min(ks) - 0.3, -0.25, max(ks) + 0.3, 0.25, 0.2, color=color)
        c.label((1, 0.45), name, pos="above")
    row(c3)
    c3.arrow((0.1, 0.1), (0.9, 0.1), color="series1", label=r"\theta", pos="above", at=0.5)
    c3.arrow((1.1, 0.1), (1.9, 0.1), color="series2", label=r"\varphi", pos="above", at=0.5)
