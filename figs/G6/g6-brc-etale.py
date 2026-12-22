"""G6, Chapter 2, fig:brc-etale. Germs of sqrt(z) over the circle |z| = 1.

The circle is drawn in perspective as the ellipse (cos t, 0.35 sin t). Over the point e^(it) the two germs of sqrt(z)
have the values +-e^(it/2). The germ with value e^(is/2) at e^(is) is drawn at the point at angle s of the curve
c(s) = ((1 + 0.12 cos(s/2)) e^(is), 1.2 + 0.32 sin(s/2)), for s from 0 to 4 pi, projected in the same perspective; the
germs at e^(it) are c(t) and c(t + 2 pi), since e^(i(t + 2 pi)/2) = -e^(it/2). The program checks that c(t) and
c(t + 2 pi) are distinct points in space, so the curve has no double point over the circle (a curve with the radius
fixed would need one, since a height f with f(t + 2 pi) = -f(t) has a zero), that the value carried
along s from 0 to 2 pi ends at -1, the other germ over 1, and that the curve closes at s = 4 pi.
The six marked points of the circle are chosen so that no two of the twelve dots overlap in the drawing.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def c3(s):
    r = 1 + 0.12 * math.cos(s / 2)
    return np.array([r * math.cos(s), r * math.sin(s), 1.2 + 0.32 * math.sin(s / 2)])


def proj(v):
    return (v[0], 0.35 * v[1] + v[2])


S = np.linspace(0, 4 * math.pi, 400)
assert min(np.linalg.norm(c3(t) - c3(t + 2 * math.pi)) for t in S[:200]) > 0.2
assert abs(cmath.exp(1j * 2 * math.pi / 2) + 1) < 1e-12
assert np.linalg.norm(c3(4 * math.pi) - c3(0)) < 1e-12
MARKS = [math.radians(d) for d in (0, 70, 140, 200, 260, 320)]
DOTS = [proj(c3(t + e)) for t in MARKS for e in (0, 2 * math.pi)]
assert min(math.dist(a, b) for i, a in enumerate(DOTS) for b in DOTS[:i]) > 0.2     # no two dots overlap

ALT = ("A circle drawn in perspective as an ellipse, with its centre 0, and above it a closed curve that winds twice "
       "round. From each of six points of the circle two dashed lines go up to two dots on the curve, the two "
       "germs of the square root. Over the point 1 the two dots are labelled 1 and minus 1.")


@figure("g6-brc-etale", size=(FULL * 0.8, 1.9), alt=ALT)
def plot(ax):
    ax.path([(math.cos(t), 0.35 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 145)], color="ink", width=0.7)
    ax.point((0, 0), r=1.6)
    ax.label((0, 0), "0", pos="below", size="footnotesize")
    ax.curve([proj(c3(s)) for s in S], width=1.1)
    for t in MARKS:
        base = (math.cos(t), 0.35 * math.sin(t))
        ax.point(base, r=1.6)
        for s in (t, t + 2 * math.pi):
            ax.helper(base, proj(c3(s)))
            ax.point(proj(c3(s)), r=1.9)
    ax.label((1, 0), "1", pos="right", size="footnotesize")
    ax.label(proj(c3(0)), "1", pos="right", size="footnotesize")
    ax.label(proj(c3(2 * math.pi)), "-1", pos="left", size="footnotesize")
    ax.label((-1, 0), "|z| = 1", pos="left", size="footnotesize")
