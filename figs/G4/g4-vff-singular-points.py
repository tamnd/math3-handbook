"""G4, Chapter 5, fig:vff-singular-points.

Four panels, each a linear field X(x) = A x of the plane with its zero at 0, drawn as arrows on a grid and with
some integral curves x(t) = e^{tA} x0: (a) a source, A = I; (b) a sink, A = -I; (c) a saddle, A = diag(1, -1);
(d) a centre, A = [[0, -1], [1, 0]].

The program checks that each drawn curve solves x' = A x, by a central difference, and that the eigenvalues of A
are 1, 1; -1, -1; 1, -1; and +-i.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

MATS = [np.eye(2), -np.eye(2), np.diag([1.0, -1.0]), np.array([[0.0, -1.0], [1.0, 0.0]])]
EIG = [[1, 1], [-1, -1], [-1, 1], [-1j, 1j]]
for A, e in zip(MATS, EIG):
    ev = sorted(np.linalg.eigvals(A), key=lambda z: (z.real, z.imag))
    assert np.allclose(ev, sorted(e, key=lambda z: (complex(z).real, complex(z).imag)))


def expm(A, t):
    """e^{tA} for the four matrices: diagonal ones entry by entry, and the rotation for the centre."""
    if np.allclose(A, np.diag(np.diag(A))):
        return np.diag(np.exp(t * np.diag(A)))
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def curves(k):
    """Pairs (x0, times) of the drawn integral curves t -> e^{tA} x0 of panel k."""
    if k in (0, 1):
        r0 = 0.1 if k == 0 else 1.1
        ts = np.linspace(0, math.log(11.0), 60)
        return [(r0 * np.array([math.cos(a), math.sin(a)]), ts)
                for a in np.linspace(0, 2 * math.pi, 8, endpoint=False)]
    if k == 2:
        out = []
        for a in (0.08, 0.3, 0.6):
            for sx in (-1, 1):
                for sy in (-1, 1):
                    out.append((np.array([sx * a, sy * 1.1]), np.linspace(0, math.log(1.1 / a), 60)))
        out.append((np.array([0.0, 1.1]), np.linspace(0, 4, 40)))
        out.append((np.array([0.0, -1.1]), np.linspace(0, 4, 40)))
        out.append((np.array([0.02, 0.0]), np.linspace(0, math.log(55), 40)))
        out.append((np.array([-0.02, 0.0]), np.linspace(0, math.log(55), 40)))
        return out
    return [(np.array([r, 0.0]), np.linspace(0, 2 * math.pi, 120)) for r in (0.3, 0.6, 0.9)]


for k, A in enumerate(MATS):
    for x0, ts in curves(k):
        for t in ts[1:-1:7]:
            d = (expm(A, t + 1e-6) @ x0 - expm(A, t - 1e-6) @ x0) / 2e-6
            assert np.linalg.norm(d - A @ (expm(A, t) @ x0)) < 1e-6 * (1 + np.linalg.norm(d))
NAMES = ["source", "sink", "saddle", "centre"]
ALT = ("Four small square panels. The first has arrows pointing straight out from the centre, the second arrows "
       "pointing straight in, the third arrows that come in along the vertical axis and leave along the horizontal "
       "axis, and the fourth arrows that circle around the centre on three circles.")


@figure("g4-vff-singular-points", size=(FULL, 1.6), panels=4, share=True, alt=ALT)
def singular_points(*axs):
    for k, ax in enumerate(axs):
        A = MATS[k]
        ax.view(-1.15, 1.15, -1.15, 1.15)
        for x0, ts in curves(k):
            pts = [expm(A, t) @ x0 for t in ts]
            ax.path([p for p in pts if max(abs(p)) <= 1.12], color="series1", width=0.7)
        for x in np.linspace(-0.9, 0.9, 5):
            for y in np.linspace(-0.9, 0.9, 5):
                v = A @ np.array([x, y])
                n = np.linalg.norm(v)
                if n > 1e-9:
                    ax.arrow((x, y), np.array([x, y]) + 0.16 * v / n, color="ink", width=0.5)
        ax.point((0, 0), r=1.7, color="series2")
        ax.text((0, -1.15), NAMES[k], pos="below", size="footnotesize")
