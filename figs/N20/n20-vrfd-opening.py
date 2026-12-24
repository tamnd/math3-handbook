"""N20, Chapter 10, fig:vrfd-opening. Three segments at 120 degrees, the diagonals of a square, and a shorter network.

The program checks the balance at each inner node and the lengths 2 sqrt(2) and 1 + sqrt(3) of the two networks for the square.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

STAR = [0.62 * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (90, 210, 330)]
CORNERS = [np.array(p) / 2 for p in ((-1, -1), (-1, 1), (1, -1), (1, 1))]
O = np.zeros(2)
P, Q = np.array([-0.5 + 0.5 / math.sqrt(3), 0]), np.array([0.5 - 0.5 / math.sqrt(3), 0])
NET = [(CORNERS[0], P), (CORNERS[1], P), (P, Q), (CORNERS[2], Q), (CORNERS[3], Q)]


def balance(p, ends):
    return np.linalg.norm(sum((np.asarray(e) - p) / np.linalg.norm(np.asarray(e) - p) for e in ends))


assert balance(O, STAR) < 1e-12 and balance(O, CORNERS) < 1e-12
assert balance(P, (CORNERS[0], CORNERS[1], Q)) < 1e-12 and balance(Q, (CORNERS[2], CORNERS[3], P)) < 1e-12
assert math.isclose(sum(np.linalg.norm(p - q) for p, q in NET), 1 + math.sqrt(3))
assert 1 + math.sqrt(3) < sum(np.linalg.norm(c) for c in CORNERS) and math.isclose(
    sum(np.linalg.norm(c) for c in CORNERS), 2 * math.sqrt(2))
ALT = ("(a) Three segments leave a point p and end at the points a1, a2 and a3. The angles between them are 120 degrees. (b) The two "
       "diagonals of a square with a right angle at the center. (c) The four corners of the same square are joined by a "
       "network of five segments with two triple points and a horizontal segment in the middle.")


@figure("n20-vrfd-opening", size=(FULL * 0.95, 1.75), panels=3, share=True, alt=ALT)
def draw(a, b, c):
    for i, (e, pos) in enumerate(zip(STAR, ("above", "below left", "below right")), 1):
        a.segment(O, e, color="accent", width=1.4)
        a.point(e, f"a_{i}", pos=pos)
    a.angle(O, STAR[2], STAR[0], r=9)
    a.label((0, 0), r"120^\circ", pos=30, gap=10, size="footnotesize")
    a.point(O, "p", pos="below", gap=4)
    square = [CORNERS[k] for k in (0, 1, 3, 2)]
    for panel in (b, c):
        panel.path(square, closed=True, color="muted", width=0.5, dash="dashed")
    for e in CORNERS:
        b.segment(O, e, color="accent", width=1.4)
        b.point(e)
        c.point(e)
    b.right_angle(O, CORNERS[2], CORNERS[3])
    b.point(O)
    for p, q in NET:
        c.segment(p, q, color="accent", width=1.4)
    c.angle(Q, CORNERS[2], CORNERS[3], r=8)
    c.label(Q, r"120^\circ", pos=0, gap=9, size="footnotesize")
    c.point(P)
    c.point(Q)
