"""G16, Chapter 2, fig:darb-ball-cpn. The unit disc and the complex projective line of area pi.

The sphere has the radius 1/2 and stands for CP^1. A point z of the disc goes to the point of the sphere with the same
angle and the height |z|^2 above the lowest point. The program asserts that the areas agree on every disc |z|^2 < s,
and that the sphere is the image of the point [z : sqrt(1 - |z|^2)] under the usual map to a sphere of radius 1/2.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R = 0.5


def sphere(z):
    """The point of the sphere of radius 1/2 with its center at height 1/2: (conj(w) z, |z|^2), w = sqrt(1 - |z|^2)."""
    z = np.asarray(z, complex)
    s = abs(z) ** 2
    p = np.sqrt(np.maximum(1 - s, 0)) * z
    return np.array([p.real, p.imag, s])


rng = np.random.default_rng(2)
Z = np.sqrt(rng.random(200)) * np.exp(2j * math.pi * rng.random(200))
P = sphere(Z)
assert np.allclose(P[0] ** 2 + P[1] ** 2 + (P[2] - R) ** 2, R ** 2, atol=1e-12)
for s in (0.25, 0.5, 0.75, 1.0):
    assert math.isclose(2 * math.pi * R * s, math.pi * s, abs_tol=1e-12)      # area of a cap of height s
h = 1e-5                                                                    # the map keeps the area element
for z in Z[abs(Z) < 0.98][:50]:
    u = (sphere(z + h) - sphere(z - h)) / (2 * h)
    v = (sphere(z + 1j * h) - sphere(z - 1j * h)) / (2 * h)
    assert math.isclose(float(np.linalg.norm(np.cross(u, v))), 1.0, abs_tol=1e-6)

EL = math.radians(18)


def flat(p):
    return np.array([p[0], math.sin(EL) * p[1] + math.cos(EL) * (p[2] - R)]).T


ALT = ("Two panels with an arrow from the left to the right one. Left, a disc with three circles inside, and the "
       "inner part shaded up to the second circle. Right, a smaller sphere with three horizontal circles. Its lower "
       "half is shaded, and a point at the top has the label x infinity.")


@figure("g16-darb-ball-cpn", size=(4.9, 2.2), panels=1, alt=ALT)
def ball(c):
    T = np.linspace(0, 2 * math.pi, 181)
    c.view(-1.3, 3.75, -1.32, 1.12)
    c.region(math.sqrt(0.5) * np.array([np.cos(T), np.sin(T)]).T, color="series1", k=0.8)
    for s, col, w in ((0.25, "muted", 0.7), (0.5, "series1", 1.2), (0.75, "muted", 0.7), (1.0, "series2", 1.4)):
        c.circle((0, 0), math.sqrt(s), color=col, width=w)
    c.point((0, 0), "0", pos="below right")
    x0 = 2.9
    lower = np.linspace(math.pi, 2 * math.pi, 91)
    arc = R * np.array([np.cos(lower), np.sin(lower)]).T
    front = np.array([R * np.cos(lower), R * math.sin(EL) * np.sin(lower)]).T
    c.region(np.concatenate([arc, front[::-1]]) + (x0, 0), color="series1", k=0.8)
    for s, col, w in ((0.25, "muted", 0.7), (0.5, "series1", 1.2), (0.75, "muted", 0.7)):
        r = math.sqrt(s * (1 - s))
        # the circle at the height s: a point is in front when its normal has a positive product with the view
        t = np.linspace(0, 2 * math.pi, 721)
        q = np.array([r * np.cos(t), r * np.sin(t), 0 * t + s])
        seen = -math.cos(EL) * q[1] + math.sin(EL) * (q[2] - R) >= 0
        for flag, dash in ((True, "solid"), (False, "dashed")):
            idx = np.flatnonzero(seen == flag)
            if len(idx) < 2:
                continue
            gap = np.flatnonzero(np.diff(idx) > 1)
            parts = np.split(idx, gap + 1)
            if len(parts) == 2 and parts[0][0] == 0 and parts[1][-1] == 720:
                parts = [np.concatenate([parts[1], parts[0]])]
            for k in parts:
                c.path((flat(q[:, k]) + (x0, 0))[::3], color=col, width=w if flag else 0.6, dash=dash)
    c.circle((x0, 0), R, color="ink", width=style.VECTOR)
    c.point((x0, R * math.cos(EL)), r"x_\infty", pos="above", color="series2", gap=4.5)
    c.arrow((1.3, 0), (2.1, 0), label=r"\Psi", at=0.5, pos="above")
    c.text((0, -1.17), r"radius $1$, area $\pi$", size="footnotesize")
    c.text((x0, -1.17), r"radius $\frac12$, area $\pi$", size="footnotesize")
