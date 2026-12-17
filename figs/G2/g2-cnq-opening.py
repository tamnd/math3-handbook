"""G2, Chapter 6, fig:cnq-opening. A double cone cut by planes at four angles.

The cone x^2 + y^2 = z^2 tan^2(alpha) with half angle alpha = 30 degrees is cut by the plane with normal
n = (sin(theta), 0, cos(theta)) through (0, 0, z0). A generator has direction g(phi) = (sin(alpha) cos(phi),
sin(alpha) sin(phi), cos(alpha)), and the point s g(phi) is on the plane when s = d / (n . g(phi)), with d = z0 cos(theta).
For theta = 0 the section is a circle; for theta below 90 - alpha = 60 degrees an ellipse; for theta = 60 degrees a
parabola; above it a hyperbola with one branch on each nappe. The program checks that each point is on the cone and
on the plane.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

ALPHA = np.radians(30)
H = 1.5
Z0 = 0.6
SMAX = H / np.cos(ALPHA)
PHI = np.linspace(0, 2 * np.pi, 721)


def g(phi):
    return np.stack([np.sin(ALPHA) * np.cos(phi), np.sin(ALPHA) * np.sin(phi), np.cos(ALPHA) * np.ones_like(phi)], -1)


def section(theta):
    """The pieces of the section, as lists of points in space, cut at |z| <= H."""
    n = np.array([np.sin(theta), 0, np.cos(theta)])
    d = Z0 * np.cos(theta)
    den = g(PHI) @ n
    s = np.where(abs(den) > 1e-9, d / np.where(abs(den) > 1e-9, den, 1), np.inf)
    ok = abs(s) <= SMAX
    pieces, cur = [], []
    for k in range(len(PHI)):
        if ok[k]:
            cur.append(s[k] * g(PHI[k]))
        elif cur:
            pieces.append(np.array(cur))
            cur = []
    if cur:
        pieces.append(np.array(cur))
    if len(pieces) > 1 and ok[0] and ok[-1]:
        pieces[0] = np.vstack([pieces[-1], pieces[0]])
        pieces.pop()
    for p in pieces:
        assert np.allclose(p[:, 0] ** 2 + p[:, 1] ** 2, (p[:, 2] * np.tan(ALPHA)) ** 2)
        assert np.allclose(p @ n, d)
    return n, pieces


def patch(theta, pieces):
    """A rectangle of the plane around the section, cut at |z| <= H + 0.15."""
    u = np.array([np.cos(theta), 0, -np.sin(theta)])
    v = np.array([0.0, 1.0, 0.0])
    c = np.array([0, 0, Z0])
    pts = np.vstack(pieces) - c
    a0, a1 = (pts @ u).min() - 0.25, (pts @ u).max() + 0.25
    b = abs(pts @ v).max() + 0.25
    if np.sin(theta) > 1e-9:
        lim = sorted([(Z0 - H - 0.15) / np.sin(theta), (Z0 + H + 0.15) / np.sin(theta)])
        a0, a1 = max(a0, lim[0]), min(a1, lim[1])
    return [c + a0 * u - b * v, c + a1 * u - b * v, c + a1 * u + b * v, c + a0 * u + b * v]


CASES = [(0, "circle"), (35, "ellipse"), (60, "parabola"), (80, "hyperbola")]
for deg, name in CASES:
    _, pcs = section(np.radians(deg))
    assert len(pcs) == (2 if name == "hyperbola" else 1)

ALT = ("Four copies of a double cone about a vertical axis, each cut by a tinted plane. Left: a horizontal plane "
       "cuts a circle. Second: a slightly tilted plane cuts a closed oval, an ellipse. Third: a plane parallel to "
       "one line of the cone cuts an open curve, a parabola. Right: a steep plane cuts both halves of the cone in "
       "a hyperbola with two branches.")


def cone(cv):
    for phi in np.linspace(0, 2 * np.pi, 13)[:-1]:
        cv.segment3(-SMAX * g(phi), SMAX * g(phi), color="muted", width=style.CONSTR)
    for z in (-H, H):
        r = z * np.tan(ALPHA)
        pts = [(r * np.cos(t), r * np.sin(t), z) for t in np.linspace(0, 2 * np.pi, 61)]
        for p, q in zip(pts, pts[1:]):
            cv.segment3(p, q, color="muted", width=style.CONSTR)


@figure("g2-cnq-opening", size=(FULL, 1.9), panels=4, share=True, view=(-70, 14), alt=ALT)
def opening(*cvs):
    for cv, (deg, name) in zip(cvs, CASES):
        theta = np.radians(deg)
        n, pieces = section(theta)
        cone(cv)
        cv.polygon3(patch(theta, pieces), fill="accent", k=0.85, opacity=0.6)
        for p in pieces:
            for a, b in zip(p, p[1:]):
                cv.segment3(a + 0.004 * n, b + 0.004 * n, color="accent", width=style.CURVE)
        cv.caption = name
