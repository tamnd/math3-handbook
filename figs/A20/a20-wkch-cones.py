"""A20, Chapter 7, fig:wkch-cones. A rank 2 picture of the support D(lambda_1) u D(lambda_2) of an element of the ring
E, with lambda - a alpha_1 - b alpha_2 drawn at lambda + (-a, -b). For nu = (-2, -4) the weights of the support that
are >= nu fill two boxes. Checked: the support points in the window are those of the two cones, and the points >= nu
are exactly the 27 points of the union of the two boxes."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

L1, L2, NU = (0, 0), (3, -1), (-2, -4)
X0, X1, Y0, Y1 = -5, 4, -6, 1


def below(p, q):
    """p <= q in the order of the picture: q - p has coordinates >= 0."""
    return p[0] <= q[0] and p[1] <= q[1]


SUPPORT = [(x, y) for x in range(X0, X1 + 1) for y in range(Y0, Y1 + 1) if below((x, y), L1) or below((x, y), L2)]
ABOVE = [p for p in SUPPORT if below(NU, p)]
BOXES = {(x, y) for (lo, hi) in ((NU, L1), (NU, L2)) for x in range(lo[0], hi[0] + 1) for y in range(lo[1], hi[1] + 1)}
assert set(ABOVE) == BOXES and len(ABOVE) == 27

ALT = ("Dots fill two quadrants that open down and to the left, with corners lambda_1 at (0, 0) and lambda_2 at "
       "(3, -1). A point nu at (-2, -4) is marked. Two shaded rectangles run from nu up to lambda_1 and up to "
       "lambda_2; they hold the 27 dots of the support that lie above nu.")


@figure("a20-wkch-cones", size=(FULL, 2.8), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(X0 - 0.6, X1 + 1.6, Y0 - 0.6, Y1 + 0.8)
    for lo, hi in ((NU, L1), (NU, L2)):
        c.region([(lo[0] - 0.3, lo[1] - 0.3), (hi[0] + 0.3, lo[1] - 0.3), (hi[0] + 0.3, hi[1] + 0.3),
                  (lo[0] - 0.3, hi[1] + 0.3)])
    c.scatter([p for p in SUPPORT if p not in BOXES], color="muted", r=1.4)
    c.scatter(sorted(BOXES), color="ink", r=1.6)
    c.point(L1, r=2.2, label=r"\lambda_1", pos="above right", halo=True)
    c.point(L2, r=2.2, label=r"\lambda_2", pos="above right", halo=True)
    c.point(NU, r=2.2, color="accent", label=r"\nu", pos="below left", halo=True)
