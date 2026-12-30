"""F11, Chapter 6, fig:hits-sphere-tower. The spheres S^0, S^1 and S^2, each the suspension of the one before.

S^0 is two points. S^1 has the poles N and S and two meridians, one through each point of S^0 on the equator.
S^2 is drawn as a sphere seen from a little above: the poles, the equator and twelve meridians, with the hidden halves
dashed. The program computes every curve from points of the unit sphere through one camera, and checks that each
meridian starts at N, ends at S and meets the equator, that the hidden parts are the parts behind the sphere, and
that the points of S^0 are the points where the meridians of S^1 cross its equator.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

W, H = 5.2, 2.25
MID = 1.25                    # the height of the equators
R1 = 0.62                     # the radius of S^1 and of S^2
X0, X1, X2 = 0.45, 1.95, 4.3  # the centers of the three panels
ELEV = math.radians(16)
U = np.array([0.0, math.sin(ELEV), math.cos(ELEV)])     # the screen up vector
D = np.array([0.0, -math.cos(ELEV), math.sin(ELEV)])    # the direction toward the viewer
assert abs(U @ D) < 1e-12


def sph(theta, phi):
    return np.array([math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta)])


def screen(p):
    return np.array([X2 + R1 * p[0], MID + R1 * (p @ U)])


def visible(p):
    return p @ D >= -1e-9


NORTH, SOUTH = sph(0, 0), sph(math.pi, 0)
assert visible(NORTH) and not visible(SOUTH)
PHIS = [math.radians(a) for a in (15, 45, 75, 105, 135, 165)]
TH = np.linspace(0, 2 * math.pi, 361)       # a full great circle through both poles
MERIDIANS = [[sph(t, p) if t <= math.pi else sph(2 * math.pi - t, p + math.pi) for t in TH] for p in PHIS]
for m in MERIDIANS:
    assert np.allclose(m[0], NORTH) and np.allclose(m[180], SOUTH) and np.allclose(m[-1], NORTH)
    eq = [q for q in m if abs(q[2]) < 1e-9]
    assert len(eq) == 2 and all(abs(np.linalg.norm(q[:2]) - 1) < 1e-9 for q in eq)
EQUATOR = [sph(math.pi / 2, a) for a in np.linspace(0, 2 * math.pi, 361)]


def pieces(curve):
    """The curve cut into runs of points that are all visible or all hidden."""
    out, run, vis = [], [curve[0]], visible(curve[0])
    for q in curve[1:]:
        if visible(q) != vis:
            out.append((vis, run + [q]))
            run, vis = [q], visible(q)
        else:
            run.append(q)
    out.append((vis, run))
    return out


for vis, run in pieces(EQUATOR):
    assert all(visible(q) == vis for q in run[:-1])

# S^1 as the suspension of S^0: the poles and two meridians through the two points of S^0.
N1, S1 = np.array([X1, MID + R1]), np.array([X1, MID - R1])
A1 = [np.array([X1 - R1, MID]), np.array([X1 + R1, MID])]
ARC = np.linspace(0, math.pi, 121)
M1 = [np.array([[X1 + s * R1 * math.sin(t), MID + R1 * math.cos(t)] for t in ARC]) for s in (-1, 1)]
for k in range(2):
    assert np.allclose(M1[k][0], N1) and np.allclose(M1[k][-1], S1) and np.allclose(M1[k][60], A1[k])
S0 = [np.array([X0, MID + 0.3]), np.array([X0, MID - 0.3])]
ALT = ("Three pictures in a row with arrows between them. On the left, two points: the sphere S^0. In the middle, a "
       "circle with the pole N at the top and the pole S at the bottom, made of two meridians that pass through "
       "two points on the equator: the sphere S^1. On the right, a sphere with the poles N and S, the equator, and "
       "meridians from N to S: the sphere S^2.")


@figure("f11-hits-sphere-tower", size=(W, H), alt=ALT)
def tower(c):
    c.view(0, W, 0, H)
    for p in S0:
        c.point(p, color="accent")
    c.label((X0, MID - R1 - 0.42), "S^0", pos="center", size="footnotesize")
    for m in M1:
        c.curve(m, width=1.0)
    c.path([A1[0], A1[1]], color="muted", width=0.4, dash="dashed")
    for p in A1:
        c.point(p, color="ink")
    c.point(N1, r"\mathrm{N}", pos="above", size="footnotesize")
    c.point(S1, r"\mathrm{S}", pos="below", size="footnotesize")
    c.label((X1, MID - R1 - 0.42), "S^1", pos="center", size="footnotesize")
    c.circle((X2, MID), R1, color="ink", width=0.6, fill=tint("accent", 0.92))
    for vis, run in pieces(EQUATOR):
        c.path([screen(q) for q in run], color="muted", width=0.5, dash="solid" if vis else "dashed")
    for m in MERIDIANS:
        for vis, run in pieces(m):
            c.path([screen(q) for q in run], color="accent", width=0.7 if vis else 0.4,
                   dash="solid" if vis else "dashed")
    c.point(screen(NORTH), r"\mathrm{N}", pos="above", size="footnotesize")
    c.point(screen(SOUTH), color="muted")
    c.label((X2, MID - R1 - 0.03), r"\mathrm{S}", pos="below", size="footnotesize")
    c.label((X2, MID - R1 - 0.42), "S^2", pos="center", size="footnotesize")
    for xa, xb in ((X0 + 0.25, X1 - R1 - 0.2), (X1 + R1 + 0.2, X2 - R1 - 0.2)):
        c.arrow((xa, MID), (xb, MID), color="muted", width=0.6)
        c.label(((xa + xb) / 2, MID + 0.02), r"\Sigma", pos="above", size="footnotesize")
