"""D5, Chapter 10, fig:macw-characters. The five additive characters of the field with 5 elements.

For each a the unit circle has the points exp(2 pi i a x / 5) with the labels x. The program checks that each map is a
character and that the sum of its values is 0 for a = 1, 2, 3, 4 and 5 for a = 0.
"""

from cmath import exp, pi

from mhb.figlib import FULL, figure


def chi(a, x):
    return exp(2j * pi * (a * x % 5) / 5)


for a in range(5):
    assert all(abs(chi(a, x + y) - chi(a, x) * chi(a, y)) < 1e-12 for x in range(5) for y in range(5))
    assert abs(sum(chi(a, x) for x in range(5)) - (5 if a == 0 else 0)) < 1e-12

ALT = ("Five unit circles in a row, for a = 0 to 4. For a = 0 all labels 0 to 4 stand at the point 1. In the other circles "
       "the labels stand at the corners of a regular pentagon. Counterclockwise from the point 1 their order is 0, 1, 2, "
       "3, 4 for a = 1; 0, 3, 1, 4, 2 for a = 2; 0, 2, 4, 1, 3 for a = 3; and 0, 4, 3, 2, 1 for a = 4.")
ORDER = {a: [x for k in range(5) for x in range(5) if a * x % 5 == k] for a in range(1, 5)}
assert ORDER == {1: [0, 1, 2, 3, 4], 2: [0, 3, 1, 4, 2], 3: [0, 2, 4, 1, 3], 4: [0, 4, 3, 2, 1]}


@figure("d5-macw-characters", size=(FULL, 1.5), panels=5, alt=ALT)
def characters(*cs):
    for a, c in enumerate(cs):
        c.segment((-1.2, 0), (1.2, 0), color="light", width=0.6)
        c.segment((0, -1.2), (0, 1.2), color="light", width=0.6)
        c.circle((0, 0), 1, color="muted", width=0.7)
        if a == 0:
            c.point((1, 0), color="accent", r=2.2)
            c.label((0.92, 0), "0,1,2,3,4", pos="left", size="scriptsize", halo=True)
        else:
            pts = [(chi(a, x).real, chi(a, x).imag) for x in ORDER[a]]
            c.path(pts, color="accent", width=0.7, closed=True)
            for x, p in zip(ORDER[a], pts):
                c.point(p, color="accent", r=1.9)
                c.label((p[0] * 1.32, p[1] * 1.32), str(x), pos="center", size="scriptsize", halo=True)
        c.caption = rf"$\chi_{a}$"
