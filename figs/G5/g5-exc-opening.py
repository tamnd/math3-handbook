"""G5, Chapter 7, fig:exc-opening. The sphere as two caps U and V that overlap in a band.

The unit sphere S^2 is seen by an orthographic camera from the direction v = (0, -cos e, sin e) with elevation
e = 20 degrees. The screen axes are X = (1, 0, 0) and Y = (0, sin e, cos e), so the outline is the unit circle. The
circles z = 1/2 and z = -1/2 bound the caps: U = {z > -1/2} lies above the lower circle and V = {z < 1/2} below the
upper circle. Their overlap is the band -1/2 < z < 1/2, tinted. The equator z = 0 is drawn in the accent with an arrow:
it is the 1-cycle d u = -d v of the band. Parts of circles behind the sphere (p . v < 0) are dashed. The program checks
that the drawn circles lie on the sphere, that the screen axes are orthonormal and orthogonal to v, that the outline
is the unit circle, and that the equator lies in both caps.
"""

import math

import numpy as np

from mhb.figlib import HALF, figure, tint

E = math.radians(20)
V = np.array([0.0, -math.cos(E), math.sin(E)])
SX = np.array([1.0, 0.0, 0.0])
SY = np.array([0.0, math.sin(E), math.cos(E)])
C = 0.5

assert abs(SX @ V) < 1e-12 and abs(SY @ V) < 1e-12 and abs(SX @ SY) < 1e-12
assert abs(np.linalg.norm(SY) - 1) < 1e-12 and abs(np.linalg.norm(V) - 1) < 1e-12


def lat(c, t):
    r = math.sqrt(1 - c * c)
    return np.array([r * math.cos(t), r * math.sin(t), c])


def screen(p):
    return np.array([p @ SX, p @ SY])


def front(p):
    return p @ V >= 0


T = np.linspace(0, 2 * math.pi, 241)
for c in (C, -C, 0.0):
    for t in T:
        assert abs(np.linalg.norm(lat(c, t)) - 1) < 1e-12
# the outline: the points of the sphere with p . v = 0 project onto the unit circle
W = np.cross(V, SX)
for t in T:
    p = math.cos(t) * SX + math.sin(t) * W
    assert abs(p @ V) < 1e-12 and abs(np.linalg.norm(screen(p)) - 1) < 1e-12
# the equator lies in U = {z > -1/2} and in V = {z < 1/2}
assert all(-C < lat(0.0, t)[2] < C for t in T)

ALT = ("A sphere drawn as a circle, with two horizontal circles at heights one half and minus one half drawn as "
       "ellipses. The band between them is tinted and marked U cap V. The cap U is everything above the lower "
       "circle, and the cap V is everything below the upper circle. The equator is drawn in colour with an arrow, "
       "a cycle that runs once round the band.")


def split(c, pts, color, width, back_dash="dashed"):
    """Draw a closed curve on the sphere: solid in front, dashed behind."""
    cur, state = [], None
    for p in pts:
        fr = front(p)
        if state is not None and fr != state:
            c.path(cur + [screen(p)], color=color, width=width if state else width * 0.6,
                   dash="solid" if state else back_dash)
            cur = []
        cur.append(screen(p))
        state = fr
    c.path(cur, color=color, width=width if state else width * 0.6, dash="solid" if state else back_dash)


@figure("g5-exc-opening", size=(HALF * 1.25, 2.5), alt=ALT)
def plot(c):
    # the visible part of the band: two latitude arcs, joined by the outline from height -C to height C
    s = math.asin(math.tan(E) * C / math.sqrt(1 - C * C))
    d = math.asin(C / math.cos(E))
    lower = [screen(lat(-C, t)) for t in np.linspace(math.pi + s, 2 * math.pi - s, 80)]
    upper = [screen(lat(C, t)) for t in np.linspace(2 * math.pi + s, math.pi - s, 80)]
    right = [np.array([math.cos(t), math.sin(t)]) for t in np.linspace(-d, d, 40)]
    left = [np.array([math.cos(t), math.sin(t)]) for t in np.linspace(math.pi - d, math.pi + d, 40)]
    c.path(lower + right + upper + left, color=None, fill=tint("accent", 0.82), closed=True)
    c.circle((0, 0), 1.0, color="ink", width=0.9)
    split(c, [lat(C, t) for t in T], "ink", 0.8)
    split(c, [lat(-C, t) for t in T], "ink", 0.8)
    split(c, [lat(0.0, t) for t in T], "accent", 1.5)
    a, b = screen(lat(0.0, 1.45 * math.pi)), screen(lat(0.0, 1.55 * math.pi))
    c.arrow(a, b, color="accent", width=1.5)
    c.label(screen(lat(0.0, 1.62 * math.pi)), "\\partial u", pos="below", color="accent")
    c.label((0.0, 0.78), "U", pos="center", halo=True)
    c.label((0.0, -0.78), "V", pos="center", halo=True)
    c.label((1.02, 0.0), "U \\cap V", pos="right")
    c.label(screen(lat(C, 0.0)) + np.array([0.05, 0.0]), "z = \\tfrac{1}{2}", pos="right", size="footnotesize")
    c.label(screen(lat(-C, 0.0)) + np.array([0.05, 0.0]), "z = -\\tfrac{1}{2}", pos="right", size="footnotesize")
