"""N6, Chapter 7, fig:fub-tonelli. A solid sliced in two directions.

The solid lies under the surface z = f(x, y) = 1/2 + x^2 y over the unit square. Left: slices x = constant; the
slice at x has the area A(x) = 1/2 + x^2/2. Right: slices y = constant; the slice at y has the area
B(y) = 1/2 + y/3. Both A and B integrate to the volume 2/3, as Tonelli's theorem says.

The program checks A and B against midpoint sums with 2000 points, and checks that both integrals are 2/3.
"""

from mhb.figlib import FULL, figure


def f(x, y):
    return 0.5 + x * x * y


def A(x):
    return 0.5 + x * x / 2


def B(y):
    return 0.5 + y / 3


N = 2000
MID = [(i + 0.5) / N for i in range(N)]
for t in (0.0, 0.3, 0.7, 1.0):
    assert abs(sum(f(t, y) for y in MID) / N - A(t)) < 1e-6
    assert abs(sum(f(x, t) for x in MID) / N - B(t)) < 1e-6
assert abs(sum(map(A, MID)) / N - 2 / 3) < 1e-6 and abs(sum(map(B, MID)) / N - 2 / 3) < 1e-6
CUTS = [0.1, 0.3, 0.5, 0.7, 0.9]
YS = [k / 40 for k in range(41)]

ALT = ("Two views in space of a solid over the unit square whose top surface rises from height 1/2 toward the "
       "corner where x and y are 1. Left: the solid is cut by five planes across the x direction; each cut is a "
       "shaded slice with a straight top edge that tilts up. Right: the same solid cut by five planes across the y direction; each slice "
       "has a curved top.")


def frame(c):
    c.axes3((1.25, 1.25, 1.75))
    for p, q in (((1, 0, 0), (1, 1, 0)), ((0, 1, 0), (1, 1, 0)), ((1, 1, 0), (1, 1, f(1, 1)))):
        c.segment3(p, q, color="muted", width=0.4)
    c.path([(1, y, f(1, y)) for y in YS], color="muted", width=0.4)
    c.path([(x, 1, f(x, 1)) for x in YS], color="muted", width=0.4)
    c.path([(0, y, f(0, y)) for y in YS], color="muted", width=0.4)
    c.path([(x, 0, f(x, 0)) for x in YS], color="muted", width=0.4)
    c.segment3((1, 0, 0), (1, 0, f(1, 0)), color="muted", width=0.4)
    c.segment3((0, 1, 0), (0, 1, f(0, 1)), color="muted", width=0.4)


@figure("n6-fub-tonelli", size=(FULL, 2.4), panels=2, view=(-130, 20), alt=ALT)
def tonelli(a, b):
    frame(a)
    for x in CUTS:
        a.polygon3([(x, 0, 0), (x, 1, 0)] + [(x, y, f(x, y)) for y in reversed(YS)], fill="accent", k=0.55,
                   opacity=0.8, edge=None)
        a.path([(x, y, f(x, y)) for y in YS], color="accent", width=0.9)
    a.caption = r"slices of area $A(x)$"
    frame(b)
    for y in CUTS:
        b.polygon3([(0, y, 0), (1, y, 0)] + [(x, y, f(x, y)) for x in reversed(YS)], fill="accent", k=0.55,
                   opacity=0.8, edge=None)
        b.path([(x, y, f(x, y)) for x in YS], color="accent", width=0.9)
    b.caption = r"slices of area $B(y)$"
