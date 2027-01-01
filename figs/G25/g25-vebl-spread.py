"""G25, Chapter 3, fig:vebl-spread. Day 1 of the puzzle of the fifteen girls: five lines that cover all points once."""

from mhb.figlib import FULL, figure

CORNERS = {1: (0.0, 0.71), 2: (3.46, 0.0), 4: (4.4, 0.76), 8: (1.75, 3.2)}
SPOT = {}
for k in range(1, 16):
    use = [p for c, p in CORNERS.items() if k & c]
    SPOT[k] = (sum(p[0] for p in use) / len(use), sum(p[1] for p in use) / len(use))
STRAIGHT = ((1, 3, 2), (4, 12, 8), (5, 15, 10))
BENT = ((6, 13, 11, 0.5), (7, 14, 9, 0.3))
LINES = STRAIGHT + tuple(t[:3] for t in BENT)
assert all(a ^ b ^ c == 0 for a, b, c in LINES)
assert sorted(k for t in LINES for k in t) == list(range(1, 16))


def bend(p, q, r, s=0.5, n=40):
    """The parabola that starts at p, passes q at the parameter s, and ends at r."""
    c = [(q[i] - (1 - s) ** 2 * p[i] - s * s * r[i]) / (2 * s * (1 - s)) for i in (0, 1)]
    return [tuple((1 - t) ** 2 * p[i] + 2 * t * (1 - t) * c[i] + t * t * r[i] for i in (0, 1))
            for t in (j / n for j in range(n + 1))]


def curve(t):
    """The curve of a bent line. It keeps away from the points that are not on the line."""
    path = bend(*(SPOT[k] for k in t[:3]), s=t[3])
    for k, p in SPOT.items():
        assert k in t[:3] or min((x - p[0]) ** 2 + (y - p[1]) ** 2 for x, y in path) > 0.15 ** 2, (t, k)
    return path


ALT = ("The tetrahedron with the fifteen numbers and five thick lines, no two with a common point: 1, 2, 3, then 4, 8, 12, then "
       "5, 10, 15, then the bent lines 6, 11, 13 and 7, 9, 14.")
PLACE = {1: "left", 2: "below", 4: "right", 8: "above", 3: "below", 5: "below", 6: "right", 7: "below", 9: "left",
         10: "right", 11: "left", 12: "right", 13: "below", 14: "right", 15: "left"}


@figure("g25-vebl-spread", size=(FULL * 0.88, 3.6), alt=ALT)
def plot(a):
    for p, q in ((1, 2), (1, 4), (1, 8), (2, 4), (2, 8), (4, 8)):
        a.segment(SPOT[p], SPOT[q], color="muted", width=0.7)
    for p, _, q in STRAIGHT:
        a.segment(SPOT[p], SPOT[q], color="accent", width=1.8)
    a.curve(curve(BENT[0]), color="ink", width=1.6)
    a.curve(curve(BENT[1]), color="ink", width=1.6, dash="dashed")
    for k, p in SPOT.items():
        a.point(p, str(k), pos=PLACE[k], r=2.2)
