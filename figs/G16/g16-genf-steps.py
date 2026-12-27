"""G16, Chapter 12, fig:genf-steps. Two closed paths with six corners for six small symplectic maps of the plane.

The step j is x' = x + a sin 2 pi (y + j/6), y' = y - a sin 2 pi (x' + j/12) with a = 0.2. It has the function
V_j(x', y) = -a (cos 2 pi (y + j/6) + cos 2 pi (x' + j/12)) / (2 pi). The discrete Hamiltonian path starts at a fixed
point of the product, found by Newton's method. The program asserts that this path closes, that the gradient of the
discrete action vanishes there and not at the general path, and that the stairs have the signed area
sum y_j (x_{j+1} - x_j).
"""

import math

import numpy as np

from mhb.figlib import figure

N, A = 6, 0.2
TAU = 2 * math.pi


def step(j, z):
    x = z[0] + A * math.sin(TAU * (z[1] + j / N))
    return np.array([x, z[1] - A * math.sin(TAU * (x + j / (2 * N)))])


def path(z):
    out = [np.asarray(z, float)]
    for j in range(N):
        out.append(step(j, out[-1]))
    return np.array(out)


def action(z):
    s = 0.0
    for j in range(N):
        (x, y), (x1, _) = z[j], z[(j + 1) % N]
        s += y * (x1 - x) + A * (math.cos(TAU * (y + j / N)) + math.cos(TAU * (x1 + j / (2 * N)))) / TAU
    return s


def gradient(z, h=1e-5):
    g = np.zeros_like(z)
    for i in np.ndindex(*z.shape):
        e = np.zeros_like(z)
        e[i] = h
        g[i] = (action(z + e) - action(z - e)) / (2 * h)
    return g


def newton(z):
    z = np.asarray(z, float)
    for _ in range(60):
        f = path(z)[-1] - z
        d = np.stack([(path(z + e)[-1] - path(z - e)[-1]) / 2e-6 for e in np.eye(2) * 1e-6], axis=-1) - np.eye(2)
        s = np.linalg.solve(d, f)
        z = z - s * min(1, 0.05 / max(np.hypot(*s), 1e-15))
    return z


Z = path(newton((0.75, 0.53)))
assert np.allclose(Z[-1], Z[0], atol=1e-10)
Z = Z[:N]
assert np.allclose(gradient(Z), 0, atol=1e-7)
GEN = np.array([(0.8, 0.45), (0.64, 0.72), (0.5, 0.98), (0.86, 1.0), (1.02, 0.88), (0.98, 0.62)])
JUMP = [np.hypot(*(step(j, GEN[j]) - GEN[(j + 1) % N])) for j in range(N)]
assert np.abs(gradient(GEN)).max() > 0.05 and min(JUMP) > 0.05
STAIRS = []
for j in range(N):
    STAIRS += [Z[j], np.array([Z[(j + 1) % N][0], Z[j][1]])]
area = -sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(STAIRS, STAIRS[1:] + STAIRS[:1])) / 2
assert math.isclose(area, sum(Z[j][1] * (Z[(j + 1) % N][0] - Z[j][0]) for j in range(N)), abs_tol=1e-12)

POSA = ("below", "left", "above left", "above", "right", "right")
POSB = ("below", "right", "left", "above", "right", "right")
ALT = (
    "Two closed paths with six black dots, z with the indices 0 to 5. (a) At each dot a solid blue arrow starts, "
    "and a dashed orange line joins its tip to the next dot. (b) Six solid blue arrows go from each dot directly "
    "to the next dot and close up. Dotted gray stairs with horizontal and vertical parts join the same dots."
)


@figure("g16-genf-steps", size=(5.0, 2.5), panels=2, share=False, alt=ALT)
def steps(a, b):
    for j in range(N):
        w = step(j, GEN[j])
        a.arrow(GEN[j], w, color="series1", width=1.2)
        a.segment(w, GEN[(j + 1) % N], color="series2", width=0.9, dash="dashed")
        b.arrow(Z[j], Z[(j + 1) % N], color="series1", width=1.2)
        a.point(GEN[j], label=f"z_{j}", pos=POSA[j], size="footnotesize")
        b.point(Z[j], label=f"z_{j}", pos=POSB[j], size="footnotesize")
    b.path(STAIRS, color="muted", width=0.9, dash="dotted", closed=True)
