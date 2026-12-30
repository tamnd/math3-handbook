"""G25, Chapter 3, fig:vebl-fifteen. The fifteen points of the space over the field with two elements on a tetrahedron.

A point is a number from 1 to 15. It is the centre of mass of the corners that are its binary digits.
"""

from mhb.figlib import FULL, figure

CORNERS = {1: (0.0, 0.71), 2: (3.46, 0.0), 4: (4.4, 0.76), 8: (1.75, 3.2)}
SPOT = {}
for k in range(1, 16):
    use = [p for c, p in CORNERS.items() if k & c]
    SPOT[k] = (sum(p[0] for p in use) / len(use), sum(p[1] for p in use) / len(use))
STRAIGHT = ((1, 3, 2), (1, 7, 6), (1, 15, 14), (3, 15, 12))
BENT = ((3, 5, 6), (7, 12, 11))
assert all(a ^ b ^ c == 0 for a, b, c in STRAIGHT + BENT)


def bend(p, q, r, n=40):
    """The parabola through three points, with q in the middle."""
    c = [2 * q[i] - (p[i] + r[i]) / 2 for i in (0, 1)]
    return [tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * c[i] + t * t * r[i] for i in (0, 1))
            for t in (j / n for j in range(n + 1))]


ALT = ("A tetrahedron with the corners 1, 2, 4 and 8. The numbers 3, 5, 6, 9, 10 and 12 are on the edges, 7, 11, 13 and 14 "
       "in the faces, and 15 in the middle. Four straight coloured lines and two bent black lines have three numbers each.")
PLACE = {1: "left", 2: "below", 4: "right", 8: "above", 3: "below", 5: "below", 6: "right", 7: "below", 9: "left",
         10: "left", 11: "left", 12: "right", 13: "above left", 14: "right", 15: "below right"}


@figure("g25-vebl-fifteen", size=(FULL * 0.88, 3.6), alt=ALT)
def plot(a):
    for p, q in ((1, 2), (1, 4), (1, 8), (2, 4), (2, 8), (4, 8)):
        a.segment(SPOT[p], SPOT[q], color="muted", width=0.7)
    for p, _, q in STRAIGHT:
        a.segment(SPOT[p], SPOT[q], color="accent", width=1.4)
    for t in BENT:
        a.curve(bend(*(SPOT[k] for k in t)), color="ink", width=1.2)
    for k, p in SPOT.items():
        a.point(p, str(k), pos=PLACE[k], r=2.0)
