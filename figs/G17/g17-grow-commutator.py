"""G17, Chapter 3, fig:grow-commutator.

(a) The angle gamma of the commutator of two rotations by alpha about perpendicular axes, with sin(gamma/4) =
sin(alpha/2)^2. The program checks this formula with matrices of three rows. (b) The way of a point P on the sphere
under h^-1, g^-1, h and g, where g and h are the rotations by 30 degrees about the axes to the right and up.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def rotation(axis, degrees):
    u = np.array(axis, float) / np.linalg.norm(axis)
    k = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])
    t = math.radians(degrees)
    return np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k


def gamma(alpha, beta):
    return 4 * math.degrees(math.asin(math.sin(math.radians(alpha / 2)) * math.sin(math.radians(beta / 2))))


E1, E2 = (1, 0, 0), (0, 1, 0)
for al, be in ((30, 30), (3, 3), (62.6, 62.6), (50, 80), (100, 100)):
    g, h = rotation(E1, al), rotation(E2, be)
    trace = np.trace(g @ h @ g.T @ h.T)
    assert abs(trace - 1 - 2 * math.cos(math.radians(gamma(al, be)))) < 1e-9
assert round(gamma(30, 30), 1) == 15.4 and round(gamma(3, 3), 3) == 0.157
LOW, HIGH = 1.0, 100.0
for _ in range(60):   # the angle with gamma = alpha
    mid = (LOW + HIGH) / 2
    LOW, HIGH = (mid, HIGH) if gamma(mid, mid) < mid else (LOW, mid)
assert round(LOW, 1) == 62.6

TURN = 30
START = rotation(E1, -38) @ rotation(E2, 42) @ np.array([0.0, 0.0, 1.0])
MOVES = [("h^{-1}", E2, -1), ("g^{-1}", E1, -1), ("h", E2, 1), ("g", E1, 1)]
PATHS, P = [], START
for _, axis, sign in MOVES:
    PATHS.append([rotation(axis, sign * t) @ P for t in np.linspace(0, TURN, 25)])
    P = PATHS[-1][-1]
G, H = rotation(E1, TURN), rotation(E2, TURN)
assert np.allclose(P, G @ H @ G.T @ H.T @ START)
VIEW = rotation((1, 0, 0), 14) @ rotation((0, 1, 0), -14)   # the camera sees the plane of the first two entries
ALT = ("On the left a curve over the angle alpha from 0 to 100 degrees. It is flat at 0, stays below a dashed straight "
       "line up to 62.6 degrees and is above it later. The point at 30 degrees has the height 15.4. On the right a "
       "sphere with a path of four arcs with arrows from a point P. The path almost closes, and it ends near P.")


def page(v):
    w = VIEW @ np.asarray(v, float)
    return w[0], w[1]


def front(points):
    """The runs of the points that are on the side of the sphere that we see."""
    out, run = [], []
    for v in points:
        if (VIEW @ v)[2] >= -1e-9:
            run.append(page(v))
        elif run:
            out.append(run)
            run = []
    return [r for r in out + [run] if len(r) > 1]


@figure("g17-grow-commutator", size=(FULL, 2.6), panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def commutator(a, b):
    s = 1 / 30
    a.axes(0, 100 * s, 0, 145 * s * 0.6, xlabel=r"\alpha", ylabel=r"\gamma", over=0.25,
           xticks=[30 * s, 60 * s, 90 * s], xticklabels=[r"30^\circ", r"60^\circ", r"90^\circ"],
           yticks=[30 * s * 0.6 * k for k in (1, 2, 3, 4)], yticklabels=[rf"{30 * k}^\circ" for k in (1, 2, 3, 4)])
    a.path([(0, 0), (100 * s, 100 * s * 0.6)], color="muted", width=0.9, dash="dashed")
    a.curve([(t * s, gamma(t, t) * s * 0.6) for t in np.linspace(0, 100, 101)], color="accent")
    a.path([(LOW * s, 0), (LOW * s, LOW * s * 0.6)], color="muted", width=0.5)
    a.point((LOW * s, LOW * s * 0.6), r=2.0)
    a.label((LOW * s, LOW * s * 0.6), r"62.6^\circ", pos="above left", size="footnotesize", gap=3)
    a.point((30 * s, gamma(30, 30) * s * 0.6), r=2.0, color="accent")
    a.label((30 * s, gamma(30, 30) * s * 0.6), r"15.4^\circ", pos="below right", size="footnotesize", gap=2)
    b.view(-1.28, 1.42, -1.12, 1.4)
    b.circle((0, 0), 1.0, color="ink", width=0.8)
    turn = np.linspace(0, 2 * math.pi, 181)
    for axis in (E1, E2):
        start = np.array([0.0, 0.0, 1.0])
        for k in range(-2, 3):   # the circles on which the points move
            base = np.cos(math.radians(30 * k)) * start + np.sin(math.radians(30 * k)) * np.array(axis, float)
            for run in front([rotation(axis, math.degrees(t)) @ base for t in turn]):
                b.path(run, color="light", width=0.4)
    for axis, name, pos in ((E1, "g", "right"), (E2, "h", "above")):
        tip = np.array(axis, float)
        b.arrow(page(tip), page(1.33 * tip), color="muted", width=0.9)
        b.point(page(tip), color="muted", r=1.4)
        b.label(page(1.33 * tip), name, pos=pos, color="muted")
    for (name, _, _), pts, pos in zip(MOVES, PATHS, ("above", "left", "below", "right")):
        run = [page(p) for p in pts]
        b.path(run, color="accent", width=1.4, arrow="->")
        b.label(run[12], name, pos=pos, color="accent", size="footnotesize", gap=2.5)
    b.point(page(START), r=2.2)
    b.label(page(START), "P", pos="above right", gap=2.5)
    b.point(page(P), r=2.2, color="accent")
