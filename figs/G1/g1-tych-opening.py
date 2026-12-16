"""G1, Chapter 9, fig:tych-opening. A basic open set of the cube [0,1]^J.

Ten coordinates of J are drawn as vertical copies of [0,1], with dots to the right for the other coordinates. The
basic open set restricts the coordinates j1, j2, j3 (the third, sixth and eighth line) to the open intervals in the
accent colour and leaves the others free. A point of the cube is a function on J, drawn as a path through one value
on each line. The program checks that the solid path takes values inside the three intervals, so it lies in the set,
and that the dashed path leaves the interval at j2, so it does not.
"""

from mhb.figlib import FULL, figure

N = 10
RESTRICT = {2: (0.55, 0.85), 5: (0.15, 0.40), 7: (0.45, 0.72)}
NAMES = {2: "j_1", 5: "j_2", 7: "j_3"}
SOLID = [0.30, 0.55, 0.70, 0.90, 0.60, 0.25, 0.35, 0.60, 0.80, 0.50]
DASHED = [0.75, 0.85, 0.62, 0.45, 0.70, 0.62, 0.80, 0.55, 0.20, 0.30]


def inside(path):
    return all(lo < path[j] < hi for j, (lo, hi) in RESTRICT.items())


assert len(SOLID) == N and len(DASHED) == N
assert inside(SOLID)
assert not inside(DASHED)
assert not (RESTRICT[5][0] < DASHED[5] < RESTRICT[5][1])
assert all(0 <= v <= 1 for v in SOLID + DASHED)
ALT = ("Ten vertical line segments side by side, each a copy of the interval from 0 to 1, with three dots at the "
       "right. On the third, sixth and eighth segments, labelled j 1, j 2 and j 3, a part of the segment is "
       "coloured. A solid broken line runs from left to right through one point on each segment and passes through "
       "the three coloured parts. A dashed broken line does the same but misses the coloured part on j 2.")


@figure("g1-tych-opening", size=(FULL * 0.9, 1.9), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.8, 10.6, -0.3, 1.15)
    for j in range(N):
        c.segment((j, 0), (j, 1), color="ink", width=0.6)
        if j in RESTRICT:
            lo, hi = RESTRICT[j]
            c.segment((j, lo), (j, hi), color="accent", width=3.0)
            c.label((j, 0), NAMES[j], pos="below", size="scriptsize", gap=3)
    for x in (10.0, 10.25, 10.5):
        c.point((x, 0.5), r=0.7, color="muted")
    c.path([(j, SOLID[j]) for j in range(N)], color="ink", width=0.9)
    c.path([(j, DASHED[j]) for j in range(N)], color="muted", width=0.9, dash="dashed")
    for j in range(N):
        c.point((j, SOLID[j]), r=1.1, color="ink")
        c.point((j, DASHED[j]), r=1.0, color="muted", hollow=True)
    c.label((0, 0), "0", pos="left", size="scriptsize", gap=4)
    c.label((0, 1), "1", pos="left", size="scriptsize", gap=4)
