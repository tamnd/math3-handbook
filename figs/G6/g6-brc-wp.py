"""G6, Chapter 2, fig:brc-wp. The function wp as a map of degree 2 from the torus to P^1.

The lattice has the periods w1 = 2 and w2 = 0.6 + 1.5i. The program sums the series of wp over the lattice points
m w1 + n w2 with |m|, |n| <= 60, and checks three facts: wp(-z) = wp(z), so z and its partner w1 + w2 - z have one value; the
three half periods give three distinct values e1, e2, e3; and the derivative (summed the same way) vanishes at the
half periods. On the left two pairs z, -z are drawn inside the parallelogram, each pair in one colour; on the right
P^1 is drawn as a sphere with the four values infinity, e1, e2, e3 and the two values of the pairs.
"""

import math

from mhb.figlib import FULL, figure

W1, W2 = 2.0, complex(0.6, 1.5)
L = [m * W1 + n * W2 for m in range(-60, 61) for n in range(-60, 61) if (m, n) != (0, 0)]


def wp(z):
    return 1 / z ** 2 + sum(1 / (z - w) ** 2 - 1 / w ** 2 for w in L)


def dwp(z):
    return -2 / z ** 3 - sum(2 / (z - w) ** 3 for w in L)


HALF = [W1 / 2, W2 / 2, (W1 + W2) / 2]
E = [wp(h) for h in HALF]
assert min(abs(E[i] - E[j]) for i in range(3) for j in range(i)) > 0.1
assert all(abs(dwp(h)) < 1e-2 * abs(dwp(0.3 + 0.2j)) for h in HALF)
PAIRS = [complex(0.45, 0.35), complex(1.2, 1.2)]
for z in PAIRS:
    assert abs(wp(-z) - wp(z)) < 1e-9 * abs(wp(z))        # wp is even, and -z = w1 + w2 - z modulo the lattice
X0 = 4.6                                           # the centre of the sphere

ALT = ("On the left a parallelogram with its four corners marked, and the midpoints of its two lower sides and its "
       "centre marked: the points with twice z in the lattice. Two pairs of points symmetric about the centre are drawn, "
       "each pair in its own colour. An arrow labelled wp goes to a sphere on the right with four marked points, "
       "infinity at the top and e1, e2, e3 on the equator, and one dot in the colour of each pair.")


def p(z, o=0):
    return (o + z.real, z.imag)


@figure("g6-brc-wp", size=(FULL * 0.8, 1.75), alt=ALT)
def plot(ax):
    ax.polygon([p(0), p(W1), p(W1 + W2), p(W2)], color="muted", width=0.6)
    for c in (0, W1, W1 + W2, W2):
        ax.point(p(c), r=1.8)
    ax.label(p(0), "0", pos="below left", size="footnotesize")
    for h, lab, pos in zip(HALF, (r"\tfrac{\omega_1}{2}", r"\tfrac{\omega_2}{2}", r"\tfrac{\omega_1 + \omega_2}{2}"),
                           ("below", "left", "above left")):
        ax.point(p(h), r=1.8)
        ax.label(p(h), lab, pos=pos, size="footnotesize")
    for col, z in zip(("series1", "series2"), PAIRS):
        ax.point(p(z), color=col, r=2.0)
        ax.point(p(W1 + W2 - z), color=col, r=2.0)
    ax.arrow((3.05, 0.75), (3.55, 0.75), width=0.7)
    ax.label((3.3, 0.75), r"\wp", pos="above", size="footnotesize")
    c = (X0, 0.75)
    ax.circle(c, 0.85, color="ink", width=0.6)
    ax.path([(X0 + 0.85 * math.cos(t), 0.75 - 0.25 * math.sin(t)) for t in [math.pi * k / 40 for k in range(41)]],
            color="muted", width=0.5)
    ax.path([(X0 + 0.85 * math.cos(t), 0.75 + 0.25 * math.sin(t)) for t in [math.pi * k / 40 for k in range(41)]],
            color="muted", width=0.5, dash="dashed")
    top = (X0, 0.75 + 0.85)
    ax.point(top, r=1.8)
    ax.label(top, r"\infty", pos="above", size="footnotesize")
    eq = [(X0 + 0.85 * math.cos(t), 0.75 - 0.25 * math.sin(t)) for t in (0.45 * math.pi, 0.8 * math.pi, 0.15 * math.pi)]
    for q, lab in zip(eq, ("e_1", "e_2", "e_3")):
        ax.point(q, r=1.8)
        ax.label(q, lab, pos="below", size="footnotesize")
    for col, q in zip(("series1", "series2"), ((X0 - 0.35, 1.15), (X0 + 0.3, 1.25))):
        ax.point(q, color=col, r=2.0)
