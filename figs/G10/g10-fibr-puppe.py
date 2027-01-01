"""G10, Chapter 2, fig:fibr-puppe. The spaces C_f, C_i and Sigma A of lem:fibr-cone-inclusion.

B is drawn as a flat ellipse, the image f(A) as a smaller ellipse inside it, and a cone as the triangle from its
apex to the two ends of the horizontal axis of its base, over the base ellipse. Left: C_f, the cone CA on f(A)
(first series colour). Middle: C_i, with the cone CA and the cone CB on all of B (second series colour); the apex of
CB is up and to the left, the apex of CA up and to the right. The arrow is the path s -> phi(s ^ a) of the proof:
from the apex of CB down to the point f(a), then up CA to its apex. Right: Sigma A, drawn as a spindle, the cone CA
with its base collapsed to one point. The program checks that f(A) lies inside B, that f(a) lies on the base of
CA, and that the path starts and ends at the two apexes and passes through f(a) at s = 1/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TH = np.linspace(0, 2 * math.pi, 145)
B = (0.0, 0.0, 1.3, 0.38)
FA = (0.45, 0.02, 0.5, 0.15)
APEX_A = np.array([0.75, 1.9])
APEX_B = np.array([-0.75, 2.3])
FA_PT = np.array([FA[0] + FA[2] * math.cos(4.3), FA[1] + FA[3] * math.sin(4.3)])


def ell(cx, cy, rx, ry):
    return np.stack([cx + rx * np.cos(TH), cy + ry * np.sin(TH)], axis=1)


def in_ell(p, e):
    return ((p[0] - e[0]) / e[2]) ** 2 + ((p[1] - e[1]) / e[3]) ** 2 <= 1 + 1e-12


assert all(in_ell(p, B) for p in ell(*FA))
assert abs(((FA_PT[0] - FA[0]) / FA[2]) ** 2 + ((FA_PT[1] - FA[1]) / FA[3]) ** 2 - 1) < 1e-12


def phi(s):
    """The path s -> phi(s ^ a): the cone coordinate 1 - 2s in CB, then 2s - 1 in CA (1 is the apex)."""
    if s <= 0.5:
        r = 1 - 2 * s
        return FA_PT + r * (APEX_B - FA_PT)
    r = 2 * s - 1
    return FA_PT + r * (APEX_A - FA_PT)


assert np.allclose(phi(0), APEX_B) and np.allclose(phi(1), APEX_A) and np.allclose(phi(0.5), FA_PT)
PATH1 = np.array([phi(s) for s in np.linspace(0, 0.5, 30)])
PATH2 = np.array([phi(s) for s in np.linspace(0.5, 1, 30)])


def cone(c, base, apex, col, k):
    cx, cy, rx, ry = base
    left, right = (cx - rx, cy), (cx + rx, cy)
    c.region([left, tuple(apex), right], color=col, k=k)
    c.segment(left, apex, color=col, width=0.9)
    c.segment(right, apex, color=col, width=0.9)
    c.point(apex, r=1.5, color=col)


def base_b(c):
    c.region(ell(*B), color="light", k=0.5, edge="ink", width=0.8)


ALT = ("Three pictures. Left: a flat grey ellipse B with a small ellipse f of A inside it, and a coloured cone C A "
       "standing on the small ellipse. Middle: the same, with a second, larger cone C B in another colour standing "
       "on all of B, its apex up and to the left; an arrow runs from the apex of C B down to a point f of a on the "
       "small ellipse and then up to the apex of C A. Right: a spindle, two cones joined at their bases, labelled "
       "Sigma A.")


@figure("g10-fibr-puppe", size=(FULL * 0.95, 2.2), panels=3, share=True, alt=ALT)
def plot(a, b, c):
    base_b(a)
    a.path(ell(*FA), color="series1", width=0.8)
    cone(a, FA, APEX_A, "series1", 0.8)
    a.label((-1.3, 0), "B", pos="left", gap=3)
    a.label(APEX_A, "C A", pos="right", gap=4, size="footnotesize")
    a.label((0, -0.38), "C_f", pos="below", gap=6)
    a.view(-1.7, 1.6, -0.8, 2.6)

    base_b(b)
    cone(b, B, APEX_B, "series2", 0.88)
    b.path(ell(*FA), color="series1", width=0.8)
    cone(b, FA, APEX_A, "series1", 0.8)
    b.path(PATH1, color="ink", width=1.1)
    b.path(PATH2, color="ink", width=1.1, arrow="->")
    b.point(FA_PT, r=1.5)
    b.label(FA_PT, "f(a)", pos="below", gap=3, size="footnotesize")
    b.label(APEX_B, "C B", pos="left", gap=4, size="footnotesize")
    b.label(APEX_A, "C A", pos="right", gap=4, size="footnotesize")
    b.label((0, -0.38), "C_i", pos="below", gap=6)
    b.view(-1.7, 1.6, -0.8, 2.6)

    top, bot = np.array([0.0, 2.0]), np.array([0.0, -0.3])
    mid_l, mid_r = np.array([-0.8, 0.85]), np.array([0.8, 0.85])
    c.region([tuple(top), tuple(mid_r), tuple(bot), tuple(mid_l)], color="series1", k=0.85)
    for p, q in ((top, mid_l), (top, mid_r), (bot, mid_l), (bot, mid_r)):
        c.segment(p, q, color="series1", width=0.9)
    c.path(ell(0.0, 0.85, 0.8, 0.18), color="series1", width=0.6, dash="dashed")
    c.point(top, r=1.5, color="series1")
    c.point(bot, r=1.5, color="series1")
    c.label((0, -0.38), r"\Sigma A", pos="below", gap=6)
    c.view(-1.7, 1.6, -0.8, 2.6)
