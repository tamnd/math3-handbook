"""G25, Chapter 3, fig:vebl-spread. Day 1 of the puzzle of the fifteen girls: five lines that cover all points once."""

from mhb.figlib import FULL, figure

CORNERS = {1: (0.0, 0.71), 2: (3.46, 0.0), 4: (4.4, 0.76), 8: (1.75, 3.2)}
SPOT = {}
for k in range(1, 16):
    use = [p for c, p in CORNERS.items() if k & c]
    SPOT[k] = (sum(p[0] for p in use) / len(use), sum(p[1] for p in use) / len(use))
STRAIGHT = ((1, 3, 2), (4, 12, 8), (5, 15, 10))
BENT = ((6, 13, 11), (7, 14, 9))
assert all(a ^ b ^ c == 0 for a, b, c in STRAIGHT + BENT)
assert sorted(k for t in STRAIGHT + BENT for k in t) == list(range(1, 16))


def bend(p, q, r, n=40):
    """The parabola through three points, with q in the middle."""
    c = [2 * q[i] - (p[i] + r[i]) / 2 for i in (0, 1)]
    return [tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * c[i] + t * t * r[i] for i in (0, 1))
            for t in (j / n for j in range(n + 1))]


ALT = ("The tetrahedron with the fifteen numbers and five thick lines without a common point: 1, 2, 3, then 4, 8, 12, then "
       "5, 10, 15, then the bent lines 6, 11, 13 and 7, 9, 14.")
PLACE = {1: "left", 2: "below", 4: "right", 8: "above", 3: "below", 5: "below", 6: "right", 7: "below", 9: "left",
         10: "right", 11: "left", 12: "right", 13: "below", 14: "right", 15: "left"}


@figure("g25-vebl-spread", size=(FULL * 0.88, 3.6), alt=ALT)
def plot(a):
    for p, q in ((1, 2), (1, 4), (1, 8), (2, 4), (2, 8), (4, 8)):
        a.segment(SPOT[p], SPOT[q], color="muted", width=0.7)
    for p, _, q in STRAIGHT:
        a.segment(SPOT[p], SPOT[q], color="accent", width=1.8)
    a.curve(bend(*(SPOT[k] for k in BENT[0])), color="ink", width=1.6)
    a.curve(bend(*(SPOT[k] for k in BENT[1])), color="ink", width=1.6, dash="dashed")
    for k, p in SPOT.items():
        a.point(p, str(k), pos=PLACE[k], r=2.2)
