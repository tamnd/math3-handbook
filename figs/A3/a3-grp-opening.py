"""A3, Chapter 1, fig:grp-opening. The eight symmetries of a square, each drawn as the square after the move.

The corners sit at four fixed places, numbered 1 to 4 counterclockwise from the top right. A symmetry g moves the
corner at the place i to the place g(i), so after the move the place j shows the number g^(-1)(j). The top row holds
the rotations e, r, r^2, r^3 (r turns by 90 degrees counterclockwise), the bottom row the reflections s, rs, r^2 s,
r^3 s, where s is the reflection in the diagonal through the place 1. The program builds the eight permutations as
products of r and s, read from right to left, checks that they are distinct, and finds the axis of each reflection
as the line of its fixed points.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 4
R = [(i + 1) % N for i in range(N)]
S = [(-i) % N for i in range(N)]
E = list(range(N))


def mul(p, q):
    return [p[q[i]] for i in range(N)]   # first q, then p


def power(p, k):
    out = E
    for _ in range(k):
        out = mul(p, out)
    return out


ELEMS = [(power(R, k), "e" if k == 0 else ("r" if k == 1 else f"r^{k}")) for k in range(N)]
ELEMS += [(mul(power(R, k), S), ("" if k == 0 else ("r" if k == 1 else f"r^{k}")) + "s") for k in range(N)]
assert len({tuple(p) for p, _ in ELEMS}) == 2 * N
assert mul(S, mul(R, S)) == power(R, N - 1)          # srs = r^(-1)

H = 0.62
ANG = [45 + 90 * i for i in range(N)]                 # place i at this angle
PLACE = [(H * math.sqrt(2) * math.cos(math.radians(a)), H * math.sqrt(2) * math.sin(math.radians(a))) for a in ANG]

ALT = ("Eight squares in two rows. Each square has its corners numbered to show where the corners of a starting "
       "square go. The top row shows the identity and the rotations by 90, 180 and 270 degrees, each marked by a "
       "curved arrow. The bottom row shows the four reflections, each with its axis dashed: two diagonals, the "
       "vertical line and the horizontal line.")


def inverse(p):
    q = [0] * N
    for i, x in enumerate(p):
        q[x] = i
    return q


def draw(c, x0, y0, p, name, k, refl):
    pts = [(x0 + a, y0 + b) for a, b in PLACE]
    c.polygon(pts, fill=tint("series1", 0.9), color="ink", width=0.8)
    inv = inverse(p)
    for j in range(N):
        a = math.radians(ANG[j])
        lab = (x0 + 1.27 * H * math.sqrt(2) * math.cos(a), y0 + 1.27 * H * math.sqrt(2) * math.sin(a))
        c.label(lab, str(inv[j] + 1), pos="center", size="footnotesize",
                color="series1" if inv[j] == 0 else "ink")
    if refl:
        fixed = [i for i in range(N) if p[i] == i]
        if fixed:                                     # the axis runs through two opposite corners
            t = math.radians(ANG[fixed[0]])
        else:                                         # the axis runs through two opposite midpoints of sides
            t = math.radians(ANG[0] + 45 * (1 + 2 * next(i for i in range(N) if p[i] == (i + 1) % N)))
        L = H * math.sqrt(2) if fixed else H + 0.14
        c.segment((x0 - L * math.cos(t), y0 - L * math.sin(t)), (x0 + L * math.cos(t), y0 + L * math.sin(t)),
                  color="series2", width=0.8, dash="dashed")
    elif k:
        c.arc((x0, y0), 0.24, 90, 90 + 90 * k - 12, color="series2", width=0.7, arrow="->")
    c.label((x0, y0 - 1.3), name, pos="center")


@figure("a3-grp-opening", size=(FULL, 2.75), alt=ALT)
def opening(c):
    for idx, (p, name) in enumerate(ELEMS):
        row, col = divmod(idx, N)
        draw(c, 2.6 * col, -2.75 * row, p, name, col, row == 1)
