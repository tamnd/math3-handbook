"""S20, Chapter 4, fig:gsq-nested (01-gsq-same-factor.md).

Squares inside squares. The first square has side 1. Each next square joins the midpoints of the sides of the one
before it. The asserts check that each area is half of the area before it, 1, 1/2, 1/4, 1/8, 1/16.
"""
from mhb.figlib import figure


def area(q):
    return abs(sum(q[i][0] * q[(i + 1) % 4][1] - q[(i + 1) % 4][0] * q[i][1] for i in range(4))) / 2


SQ = [[(0, 0), (1, 0), (1, 1), (0, 1)]]
for _ in range(4):
    q = SQ[-1]
    SQ.append([((q[i][0] + q[(i + 1) % 4][0]) / 2, (q[i][1] + q[(i + 1) % 4][1]) / 2) for i in range(4)])
for k, q in enumerate(SQ):
    assert abs(area(q) - 0.5 ** k) < 1e-12


@figure("s20-gsq-nested", size=(2.3, 2.3), alt="A square with four smaller squares nested inside it. Each one is turned by 45 degrees and has its corners at the midpoints of the sides of the square around it. The squares are shaded darker towards the middle and marked with their areas 1, one half, one quarter, one eighth and one sixteenth.")
def nested(c):
    for k, q in enumerate(SQ):
        c.region(q, color="accent", k=0.92 - 0.12 * k, edge="ink")
    tags = ["1", "\\tfrac12", "\\tfrac14", "\\tfrac18", "\\tfrac1{16}"]
    spots = [(0.07, 0.07), (0.5, 0.11), (0.23, 0.5), (0.5, 0.33), (0.5, 0.5)]
    for t, p in zip(tags, spots):
        c.label(p, t, pos="center", size="scriptsize")
