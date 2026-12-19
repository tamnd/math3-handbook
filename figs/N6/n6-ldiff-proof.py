"""N6, Chapter 10, fig:ldiff-proof. The idea of the proof of Lebesgue's differentiation theorem.

f is a step function with eight steps of length 1/8 on [0, 1] and f = 0 outside. The continuous g agrees with f
except on the intervals [t - d, t + d] around the nine jumps t = 0, 1/8, ..., 1, where it is linear, with d = 0.02.
Then |h| = |f - g| is a sum of tents of height |J|/2 and half width d, one at each jump J, so ||h||_1 = d sum |J| / 2
exactly, and the primitive of |h| is exact. Mh is the largest average of |h| over the radii r = 0.0005, ..., 0.5;
larger radii give averages below ||h||_1 / 1 < alpha. The set {Mh > alpha} is found on a grid of step 0.0025 and
its ends by bisection.

The program checks ||h||_1 = 0.046, the total length of {Mh > 0.2} to two places, and the bound 3 ||h||_1 / alpha.
"""

from mhb.figlib import FULL, figure

VALUES = [0.5, 1.0, 0.7, 1.2, 0.5, 1.0, 0.8, 1.1]
D = 0.02
ALPHA = 0.2
JUMPS = [(k / 8, (VALUES[k] if k < 8 else 0) - (VALUES[k - 1] if k > 0 else 0)) for k in range(9)]


def f(x):
    return VALUES[int(8 * x)] if 0 <= x < 1 else (VALUES[7] if x == 1 else 0.0)


def g(x):
    for t, j in JUMPS:
        if abs(x - t) < D:
            left = f(t - D)
            return left + j * (x - t + D) / (2 * D)
    return f(x)


def tent(x, t, h):
    return max(0.0, 1 - abs(x - t) / h)


def absh(x):
    return sum(abs(j) / 2 * tent(x, t, D) for t, j in JUMPS)


def P(x, c, h):
    t = min(max((x - c) / h, -1.0), 1.0)
    return h * (0.5 + t - t * abs(t) / 2)


def H(x):
    return sum(abs(j) / 2 * P(x, t, D) for t, j in JUMPS)


RADII = [0.0005 * k for k in range(1, 1001)]


def M(x):
    return max((H(x + r) - H(x - r)) / (2 * r) for r in RADII)


NORM = H(3) - H(-3)
assert abs(NORM - D * sum(abs(j) for _, j in JUMPS) / 2) < 1e-12 and round(NORM, 3) == 0.046, NORM
assert all(abs(f(x) - g(x)) - absh(x) < 1e-12 for x in [k / 997 for k in range(-50, 1050)])

COARSE = [-0.1 + 0.0025 * k for k in range(481)]
PIECES = []
for x in COARSE:
    if M(x) > ALPHA:
        if PIECES and x - PIECES[-1][1] < 0.003:
            PIECES[-1][1] = x
        else:
            PIECES.append([x, x])


def edge(inside, outside):
    for _ in range(30):
        mid = (inside + outside) / 2
        if M(mid) > ALPHA:
            inside = mid
        else:
            outside = mid
    return inside


PIECES = [[edge(a, a - 0.0025), edge(b, b + 0.0025)] for a, b in PIECES]
LENGTH = sum(b - a for a, b in PIECES)
BOUND = 3 * NORM / ALPHA
assert round(LENGTH, 2) == 0.08 and round(BOUND, 2) == 0.69, (LENGTH, BOUND)

ALT = ("Two graphs. Left: a step function on [0, 1] with eight steps between 0.5 and 1.2, and a continuous function "
       "that follows it and has steep straight pieces at the jumps. Right: the difference, a row of thin tents at "
       "the jumps, and its maximal function, which has a peak at each jump and is small between them. A dashed line "
       "at height 0.2; near the larger jumps the maximal function is above it, on short thick segments of the axis.")


@figure("n6-ldiff-proof", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def proof(a, b):
    a.axes(-0.15, 1.2, 0, 1.4, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1],
           origin=(-0.15, 0), zero="", over=0.12)
    for k, v in enumerate(VALUES):
        a.segment((k / 8, v), ((k + 1) / 8, v), color="ink", width=1.6)
    a.segment((-0.15, 0), (0, 0), color="ink", width=1.6)
    a.segment((1, 0), (1.2, 0), color="ink", width=1.6)
    pts = [(-0.15, 0.0)]
    for t, j in JUMPS:
        pts += [(t - D, g(t - D)), (t + D, g(t + D))]
    pts.append((1.2, 0.0))
    a.path(pts, color="accent", width=0.9)
    a.caption = r"$f$ and $g$"
    b.axes(-0.15, 1.2, 0, 0.62, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.2],
           origin=(-0.15, 0), zero="", over=0.05)
    b.segment((-0.15, ALPHA), (1.2, ALPHA), color="muted", width=0.6, dash="dashed")
    b.label((1.2, ALPHA), r"\alpha", pos="above left")
    tents = [(-0.15, 0.0)]
    for t, j in JUMPS:
        tents += [(t - D, 0.0), (t, abs(j) / 2), (t + D, 0.0)]
    tents.append((1.2, 0.0))
    b.path(tents, color="ink", width=0.7)
    b.function(M, -0.15, 1.2, n=540, color="accent", width=1.0)
    for lo, hi in PIECES:
        b.segment((lo, 0), (hi, 0), color="accent", width=3.0)
    b.caption = r"$|h|$ and $Mh$"
