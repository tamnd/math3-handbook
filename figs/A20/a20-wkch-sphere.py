"""A20, Chapter 7, fig:wkch-sphere. For sl3 and Lambda + rho = 7 omega_1 + 7 omega_2, the weights lambda + rho with
|lambda + rho|^2 = |Lambda + rho|^2, drawn with omega_1 = (1/2, sqrt 3 / 2) and omega_2 = (-1/2, sqrt 3 / 2),
so that the cone below Lambda + rho opens downward. Checked: the circle
x^2 + xy + y^2 = 147 holds 18 points of Lambda + rho + Q; 6 form the W-orbit of (7, 7), 8 more lie in the cone
Lambda + rho - Q_+, and 4 do not."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

TOP = (7, 7)
NORM = TOP[0] ** 2 + TOP[0] * TOP[1] + TOP[1] ** 2
S3 = math.sqrt(3) / 2


def xy(p):
    return ((p[0] - p[1]) / 2, (p[0] + p[1]) * S3)


def below(p):
    """Is TOP - p = a alpha_1 + b alpha_2 with integers a, b >= 0?  alpha_1 = (2, -1), alpha_2 = (-1, 2)."""
    u, v = TOP[0] - p[0], TOP[1] - p[1]
    a3, b3 = 2 * u + v, u + 2 * v
    return a3 % 3 == 0 and b3 % 3 == 0 and a3 >= 0 and b3 >= 0


def orbit(p):
    seen, todo = {p}, [p]
    while todo:
        x, y = todo.pop()
        for q in ((-x, x + y), (x + y, -y)):
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


PTS = [(x, y) for x in range(-20, 21) for y in range(-20, 21) if x * x + x * y + y * y == NORM and (x - y) % 3 == 0]
ORB = orbit(TOP)
OTHER = [p for p in PTS if below(p) and p not in ORB]
OUT = [p for p in PTS if not below(p)]
assert len(PTS) == 18 and ORB <= set(PTS) and len(ORB) == 6 and len(OTHER) == 8 and len(OUT) == 4
assert all(below(p) for p in ORB)
assert (-11, 13) in OTHER

R = math.sqrt(NORM)
ALT = ("A circle of radius about 12 around the origin, which stands for the point lambda + rho = 0. A cone opens "
       "downward from the top point 7 omega_1 + 7 omega_2, bounded by two rays. Six black dots form a regular "
       "hexagon on the circle: the orbit. Eight open dots on the circle inside the cone are the other points of the "
       "sphere below Lambda. Four grey dots on the circle lie outside the cone.")


@figure("a20-wkch-sphere", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-14.5, 14.5, -13.5, 13.5)
    c.circle((0, 0), R, color="accent", width=0.8)
    top = xy(TOP)
    for d in ((-2, 1), (1, -2)):                  # -alpha_1 and -alpha_2 in the omega coordinates
        end = xy((TOP[0] + 9 * d[0], TOP[1] + 9 * d[1]))
        c.path([top, end], color="muted", width=0.5, dash="dashed")
    c.point((0, 0), r=1.2, color="muted")
    for p in OUT:
        c.point(xy(p), r=1.6, color="muted")
    for p in OTHER:
        c.point(xy(p), r=2.0, hollow=True, color="accent")
    for p in sorted(ORB):
        c.point(xy(p), r=2.2)
    c.label(top, r"\Lambda + \rho", pos="above right", size="scriptsize", halo=True)
    c.label(xy((-11, 13)), "(-11, 13)", pos="above left", size="scriptsize", halo=True)
