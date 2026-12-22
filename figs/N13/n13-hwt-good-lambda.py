"""N13, Chapter 9, fig:hwt-good-lambda. The sets of the good lambda inequality for the Hilbert transform on the line.

f is 1 on [-1, -0.5] and on [0.5, 1.5] and 0 elsewhere. For a step function the truncated integrals and the means over (x - r, x + r) are
largest in absolute value at a radius that is the distance of x from a jump, or for r -> 0. So H*f and Mf are exact. alpha is 0.3 and
gamma is 2. The program prints the lengths of the sets and checks that the third set lies in the second and this in the first.
"""

import numpy as np

from mhb.figlib import FULL, figure

JUMPS = (-1.0, -0.5, 0.5, 1.5)
BLOCKS = ((-1.0, -0.5), (0.5, 1.5))
ALPHA, GAMMA = 0.3, 2.0


def part(u, v):  # the integral of 1/t over [u, v] without 0
    return np.log(np.abs(v)) - np.log(np.abs(u)) if u < v else 0.0


def truncated(x, e):  # the integral of f(y)/(x - y) over |x - y| > e
    return sum(part(max(x - b, e), x - a) + part(x - b, min(x - a, -e)) for a, b in BLOCKS) / np.pi


def mean(x, r):
    return sum(max(0.0, min(b, x + r) - max(a, x - r)) for a, b in BLOCKS) / (2 * r)


def both(x):
    radii = [abs(x - j) for j in JUMPS] + [1e-9]
    return max(abs(truncated(x, e)) for e in radii), max(mean(x, r) for r in radii)


X = np.linspace(-3, 4, 7001) + 0.00037
V = np.array([both(float(x)) for x in X])
SETS = [V[:, 0] > ALPHA, V[:, 0] > 2 * ALPHA, (V[:, 0] > 2 * ALPHA) & (V[:, 1] <= GAMMA * ALPHA)]
LENGTHS = [float(s.mean() * 7) for s in SETS]
assert not SETS[0][0] and not SETS[0][-1]
assert [f"{x:.2f}" for x in LENGTHS] == ["2.76", "0.93", "0.54"], LENGTHS

ALT = ("A curve over the line from -3 to 4 with sharp peaks at the four ends of two gray blocks. Horizontal dashed lines mark the "
       "heights 0.3 and 0.6. Below the axis three rows of bars: a long row where the curve is above 0.3, shorter bars where it is "
       "above 0.6, and still shorter bars near the peaks for the set of the inequality.")


def runs(s):
    d = np.diff(np.concatenate([[0], s.astype(int), [0]]))
    return [(float(X[i]), float(X[j - 1])) for i, j in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0])]


@figure("n13-hwt-good-lambda", size=(FULL * 0.95, 2.7), aspect="auto", alt=ALT)
def good_lambda(c):
    for a, b in BLOCKS:
        c.region([(a, 0), (b, 0), (b, 1), (a, 1)], color="ink", k=0.9)
    c.axes(-3, 4, 0, 1.8, xlabel="x", ylabel="", xticks=[-1, -0.5, 0.5, 1.5], yticks=[ALPHA, 2 * ALPHA, 1], xticklabels=[],
           yticklabels=[r"\alpha", r"2\alpha", "1"], origin=(-3, 0), zero="", over=0.15)
    for h in (ALPHA, 2 * ALPHA):
        c.path([(-3, h), (4, h)], color="muted", width=0.7, dash="dashed")
    c.curve([(float(x), min(1.8, float(v))) for x, v in zip(X[::7], V[::7, 0])], color="accent", width=1.2)
    for s, y, col, tex in zip(SETS, (-0.2, -0.42, -0.64), ("muted", "ink", "accent"),
                              (r"H^* f > \alpha", r"H^* f > 2\alpha", r"H^* f > 2\alpha,\ Mf \le 2\alpha")):
        for a, b in runs(s):
            c.path([(a, y), (b, y)], color=col, width=3.2)
        c.label((2.6, y), tex, pos="right", size="scriptsize", gap=2)
