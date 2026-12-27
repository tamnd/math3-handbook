"""T4, Chapter 2, fig:glaw-fp-grid.

The nine points of y^2 = x^3 + x + 1 over F_5: O and the eight points of the 5 by 5 grid of residues, each labelled
by its multiple of P = (0, 1). The line y = 4x + 1 through P and 2P = (4, 2) is drawn as the real line y = 4x + 1 cut
into pieces modulo 5 in the y-direction, so that it wraps around the grid. Its points in the grid are (0, 1),
(1, 0), (2, 4), (3, 3) and (4, 2), and three of them lie on the curve: P, 2P and 6P = (2, 4).

The method: the program lists the points of the curve and the multiples of P by the formulas over F_5, and checks
that the line meets the curve in exactly P, 2P and 6P.
"""

from mhb.figlib import FULL, figure

PR, A, B = 5, 1, 1


def on(x, y):
    return (y * y - x ** 3 - A * x - B) % PR == 0


def add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    (x1, y1), (x2, y2) = p, q
    if x1 == x2 and (y1 + y2) % PR == 0:
        return None
    if x1 != x2:
        lam = (y2 - y1) * pow(x2 - x1, -1, PR) % PR
    else:
        lam = (3 * x1 * x1 + A) * pow(2 * y1, -1, PR) % PR
    x3 = (lam * lam - x1 - x2) % PR
    return (x3, (lam * (x1 - x3) - y1) % PR)


POINTS = [(x, y) for x in range(PR) for y in range(PR) if on(x, y)]
MULT = {}
q = None
for k in range(1, 10):
    q = add(q, (0, 1))
    if q is not None:
        MULT[q] = k
assert q is None and len(POINTS) == 8 and set(MULT) == set(POINTS)
LINE = [(x, (4 * x + 1) % PR) for x in range(PR)]
assert [p for p in LINE if on(*p)] == [(0, 1), (2, 4), (4, 2)]
assert MULT[(0, 1)] == 1 and MULT[(4, 2)] == 2 and MULT[(2, 4)] == 6


WHERE = {(0, 1): "left", (2, 4): "left", (3, 4): "above left", (4, 2): "right", (4, 3): "left"}


def name(k):
    return "P" if k == 1 else f"{k}P"


ALT = ("A five by five grid of dots for the residues x and y from 0 to 4. Eight of the dots are marked as points of "
       "the curve and labelled P, 2P, ..., 8P; they come in pairs at the heights 1 and 4 or 2 and 3, symmetric under "
       "y -> -y modulo 5. Parallel line pieces of slope 4 run up through the grid, wrapping from the top back to the "
       "bottom, and pass through P, 2P and 6P.")


@figure("t4-glaw-fp-grid", size=(FULL * 0.62, 3.0), alt=ALT)
def grid(c):
    c.view(-1.1, 5.0, -1.3, 4.7)
    for x in range(PR):
        c.label((x, -0.85), str(x), pos="center")
        c.label((-0.75, x), str(x), pos="center")
        for y in range(PR):
            c.point((x, y), r=0.9, color="muted")
    c.label((2.0, -1.2), "x", pos="center")
    c.label((-1.05, 2.0), "y", pos="center")
    c.polygon([(-0.5, -0.5), (4.5, -0.5), (4.5, 4.5), (-0.5, 4.5)], color="muted", width=0.4)
    # y = 4x + 1 - 5k, drawn where it lies in the square [-0.5, 4.5] x [-0.5, 4.5]
    for k in range(5):
        x0 = max(-0.5, (-0.5 - 1 + 5 * k) / 4)
        x1 = min(4.5, (4.5 - 1 + 5 * k) / 4)
        if x0 < x1:
            c.segment((x0, 4 * x0 + 1 - 5 * k), (x1, 4 * x1 + 1 - 5 * k), color="series1", width=0.7)
    for p in POINTS:
        c.point(p, r=2.2)
        c.label(p, name(MULT[p]), pos=WHERE.get(p, "above right"), gap=2.5)
