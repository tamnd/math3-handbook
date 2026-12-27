"""G16, Chapter 12, fig:genf-ring. A map of a ring with exactly two fixed points.

The map is the flow of H = y^2/2 - d (1 - y^2)^2 cos 2 pi x for a short time T, with y from -1 to 1. The lines
y = -1 and y = 1 move by -T and T. In the picture of the ring the angle is 2 pi x and the square of the radius is a
linear function of y, so the picture keeps the areas up to a factor. The program asserts that the map keeps the area,
that the boundary moves as stated, and that only the points (0, 0) and (1/2, 0) are fixed.
"""

import math

import numpy as np

from mhb.figlib import figure, style

TAU = 2 * math.pi
D, T = 0.14, 0.36


def field(z):
    x, y = z
    return np.array([y + 4 * D * y * (1 - y * y) * np.cos(TAU * x), -TAU * D * (1 - y * y) ** 2 * np.sin(TAU * x)])


def phi(x, y, n=120):
    z = np.array([np.asarray(x, float) + 0 * np.asarray(y, float), np.asarray(y, float) + 0 * np.asarray(x, float)])
    h = T / n
    for _ in range(n):
        k1 = field(z)
        k2 = field(z + h / 2 * k1)
        k3 = field(z + h / 2 * k2)
        k4 = field(z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return z


S = np.linspace(0, 1, 41)
for s in (-1.0, 1.0):
    assert np.allclose(phi(S, s), [S + s * T, s + 0 * S], atol=1e-9)
X, Y = np.meshgrid(np.arange(200) / 200, np.linspace(-1, 1, 201))
W = phi(X, Y)
MOVE = np.hypot(W[0] - X, W[1] - Y)
NEAR = np.minimum.reduce([np.hypot((X - c + 0.5) % 1 - 0.5, Y) for c in (0, 0.5)])
assert MOVE[NEAR > 0.02].min() > 0.003 and np.allclose(phi(np.array([0, 0.5]), 0.0), [[0, 0.5], [0, 0]], atol=1e-12)
h = 1e-5
U, V = X[1:-1], Y[1:-1]
DX, DY = (phi(U + h, V) - phi(U - h, V)) / (2 * h), (phi(U, V + h) - phi(U, V - h)) / (2 * h)
DET = DX[0] * DY[1] - DX[1] * DY[0]
assert np.allclose(DET, 1, atol=1e-6)
# Near the two points the derivative does not have the eigenvalue 1, so no other fixed point is close to them.
for c in (0, 0.5):
    m = np.stack([(phi(c + h, 0.0) - phi(c - h, 0.0)) / (2 * h), (phi(c, h) - phi(c, -h)) / (2 * h)], axis=-1)
    assert abs(np.linalg.det(m - np.eye(2))) > 0.3


def flat(x, y):
    r = np.sqrt(1 + 3 * (np.asarray(y) + 1) / 2)
    return np.stack([r * np.cos(TAU * np.asarray(x)), r * np.sin(TAU * np.asarray(x))], axis=-1)


YS = np.linspace(-1, 1, 41)
ALT = (
    "(a) A ring between two black circles. Twelve blue curves go from the inner circle to the outer circle and "
    "wind around the ring in the same way. Two black dots lie in the middle of the ring, one on the left and one "
    "on the right. (b) A horizontal strip with black boundary lines and five dashed vertical segments. Five blue "
    "curves cross the strip from the lower left to the upper right. The first, the third and the fifth curve meet "
    "their dashed segment in a black dot at half the height."
)


@figure("g16-genf-ring", size=(5.2, 2.4), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def ring(a, b):
    b.aspect = "auto"
    a.view(-2.1, 2.1, -2.1, 2.1)
    for r in (1, 2):
        a.circle((0, 0), r, color="ink", width=1.0)
    for k in range(12):
        a.path(flat(*phi(k / 12 + 0 * YS, YS)), color="series1", width=1.1)
    for c in (0, 0.5):
        a.point(flat(c, 0.0), r=2.2)
    b.view(-0.45, 1.45, -1.25, 1.25)
    for s in (-1, 1):
        b.segment((-0.4, s), (1.4, s), color="ink", width=1.0)
    for k in range(5):
        x = k / 4
        b.segment((x, -1), (x, 1), color="muted", width=0.7, dash="dashed")
        b.path(phi(x + 0 * YS, YS).T, color="series1", width=1.2)
        if k % 2 == 0:
            b.point((x, 0), r=2.2)
