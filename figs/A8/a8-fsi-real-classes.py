"""A8, Chapter 10, fig:fsi-real-classes. The map C -> C^{-1} on the conjugacy classes of A_4 and of C_7.

The program builds A_4 as the even permutations of four points, finds its four classes, and checks that the inverse
map fixes the classes of 1 and (1 2)(3 4) and swaps those of (1 2 3) and (1 3 2). For C_7 = <g>, written as Z/7,
each element is its own class; the inverse map k -> -k fixes only 0 and swaps k with 7 - k. With g^k placed at the
angle 90 - 360k/7 degrees, g^k and g^{7-k} are mirror images in the upright axis, so the swaps are level chords.
"""

import itertools
import math

from mhb.figlib import FULL, figure


def pmul(p, q):
    return tuple(p[q[i]] for i in range(4))


def pinv(p):
    q = [0] * 4
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


A4 = [p for p in itertools.permutations(range(4))
      if sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b]) % 2 == 0]
CL = []
for g in A4:
    if not any(g in C for C in CL):
        CL.append(frozenset(pmul(pmul(h, g), pinv(h)) for h in A4))
assert len(CL) == 4
REPS = [(0, 1, 2, 3), (1, 0, 3, 2), (1, 2, 0, 3), (2, 0, 1, 3)]     # 1, (1 2)(3 4), (1 2 3), (1 3 2)
IDX = [next(i for i, C in enumerate(CL) if r in C) for r in REPS]
assert sorted(IDX) == [0, 1, 2, 3]
INV = [IDX.index(next(i for i, C in enumerate(CL) if pinv(r) in C)) for r in REPS]
assert INV == [0, 1, 3, 2]
C7 = [(-k) % 7 for k in range(7)]
assert [k for k in range(7) if C7[k] == k] == [0] and all(C7[k] == 7 - k for k in range(1, 7))
for k in range(1, 7):
    a, b = math.radians(90 - 360 * k / 7), math.radians(90 - 360 * (7 - k) / 7)
    assert abs(math.sin(a) - math.sin(b)) < 1e-12 and abs(math.cos(a) + math.cos(b)) < 1e-12

ALT = ("Left: the four classes of A 4 as dots; the classes of 1 and of (1 2)(3 4) have loops, fixed by inversion; a "
       "double arrow joins the classes of (1 2 3) and (1 3 2). Right: the seven elements 1, g, ..., g to the 6 of "
       "C 7 on a circle with 1 at the top; 1 has a loop, and level double arrows join g with g to the 6, g squared "
       "with g to the 5, and g cubed with g to the 4.")

NAMES = ["1", "(1\\,2)(3\\,4)", "(1\\,2\\,3)", "(1\\,3\\,2)"]


def loop(c, p):  # a loop above the point p
    pts = [(p[0] + 0.25 * math.cos(math.radians(t)), p[1] + 0.25 + 0.25 * math.sin(math.radians(t)))
           for t in range(-60, 241, 6)]
    c.path(pts, color="accent", width=0.6, arrow="->")


@figure("a8-fsi-real-classes", size=(FULL, 2.0), alt=ALT)
def real_classes(c):
    xs = [0.3, 1.9, 3.7, 5.7]
    for k, (x, n) in enumerate(zip(xs, NAMES)):
        c.point((x, 0), n, pos="below", size="scriptsize")
        if INV[k] == k:
            loop(c, (x, 0))
    c.path([(xs[2] + 0.5 * (1 - math.cos(math.radians(t))) * (xs[3] - xs[2]) / 1.0 * 1.0,
             0.35 * math.sin(math.radians(t))) for t in range(10, 171, 5)], color="accent", width=0.6, arrow="<->")
    c.label((3.0, 1.45), "A_4", pos="center", size="footnotesize")

    o, rad = (9.6, 0.0), 1.45
    pos = [(o[0] + rad * math.cos(math.radians(90 - 360 * k / 7)), o[1] + rad * math.sin(math.radians(90 - 360 * k / 7)))
           for k in range(7)]
    for k, p in enumerate(pos):
        name = "1" if k == 0 else ("g" if k == 1 else f"g^{k}")
        c.point(p, name, pos="below" if k == 0 else 90 - 360 * k / 7, size="footnotesize")
    loop(c, pos[0])
    for k in range(1, 4):
        a, b = pos[k], pos[7 - k]
        c.arrow((b[0] + 0.2, b[1]), (a[0] - 0.2, a[1]), color="accent", width=0.6, both=True)
    c.label((o[0] - 2.4, 1.45), "C_7", pos="center", size="footnotesize")
