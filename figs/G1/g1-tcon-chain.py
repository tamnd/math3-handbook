"""G1, Chapter 4, fig:tcon-chain. Unions of connected sets: a common point, and a chain.

(a) Three ellipses through a common point p, at the angles 90, 30 and -30 degrees; each ellipse has p on its boundary
at the end of its long axis. (b) A chain of five ellipses, each meeting the next. The program checks that p lies on
all three ellipses of (a), and that in (b) the ellipse k and the ellipse k + 1 have a common point, while the
ellipses k and k + 2 do not, so that the chain has no common point.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([0.0, -0.75])


def ell(c, a, b, phi, n=120):
    u = np.array([math.cos(phi), math.sin(phi)])
    v = np.array([-u[1], u[0]])
    return [c + a * math.cos(t) * u + b * math.sin(t) * v for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def inside(p, c, a, b, phi):
    u = np.array([math.cos(phi), math.sin(phi)])
    d = np.asarray(p) - c
    return (d @ u / a) ** 2 + (d @ np.array([-u[1], u[0]]) / b) ** 2 <= 1 + 1e-9


PETALS = []
for deg in (90, 150, 30):
    phi = math.radians(deg)
    a = 0.8
    c = P + a * np.array([math.cos(phi), math.sin(phi)])
    PETALS.append((c, a, 0.28, phi))
    assert abs(np.linalg.norm(P - c) - a) < 1e-12 and inside(P, c, a, 0.28, phi)
CHAIN = [(np.array([-1.5 + 0.75 * k, 0.15 * (-1) ** k]), 0.5, 0.3, -((-1) ** k) * 0.3) for k in range(5)]
for k in range(4):
    pts = ell(*CHAIN[k], n=720) + [CHAIN[k][0]]
    assert any(inside(p, *CHAIN[k + 1]) for p in pts)
for k in range(3):
    pts = [CHAIN[k][0] + s * (q - CHAIN[k][0]) for q in ell(*CHAIN[k], n=360) for s in np.linspace(0, 1, 12)]
    assert not any(inside(p, *CHAIN[k + 2]) for p in pts)
ALT = ("Two panels. (a) Three thin filled ellipses, like petals, all touching at one point p at the bottom. (b) Five "
       "filled ellipses in a row, tilted up and down in turn, each overlapping the next one only.")


@figure("g1-tcon-chain", size=(FULL, 1.8), panels=2, alt=ALT)
def chain(a, b):
    a.view(-1.5, 1.5, -1.0, 1.0)
    for e in PETALS:
        a.region(ell(*e), color="accent", k=0.6, edge="accent")
    a.point(P, r=1.8)
    a.label(P, "p", pos="below", size="footnotesize", gap=3)
    b.view(-2.3, 2.3, -1.0, 1.0)
    for k, e in enumerate(CHAIN):
        b.region(ell(*e), color="accent", k=0.6, edge="accent")
        b.label(e[0] + np.array([0, -0.55 if k % 2 == 0 else 0.55]), f"A_{k + 1}", pos="center", size="footnotesize")
