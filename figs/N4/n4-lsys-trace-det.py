"""N4, Chapter 2, fig:lsys-trace-det. The trace-determinant plane with a small portrait in each region.

The axes are T = tr A and D = det A. Below D = 0 lie the saddles; above it the parabola D = T^2/4 (accent)
separates the nodes (outside) from the foci (inside), and the half-axis T = 0, D > 0 carries the centers. For each
region the program builds a matrix with a chosen (T, D): diag of the real roots for saddles and nodes, and
[[T/2, -b], [b, T/2]] with b = sqrt(D - T^2/4) for foci and centers. It checks the trace, the determinant and the
type of the matrix by the rule of the classification, and draws its portrait, scaled to the size of its largest
eigenvalue, in a small square centered at (T, D).
"""

import math

import numpy as np
from n4kit import draw_orbit, inflow_starts, linear_orbit

from mhb.figlib import FULL, figure, style

PLACES = [("saddle", (-2.4, -1.3)), ("stable node", (-3.5, 1.35)), ("unstable node", (3.5, 1.35)),
          ("stable focus", (-1.4, 3.3)), ("unstable focus", (1.4, 3.3)), ("center", (0.0, 5.0))]


def matrix(T, D):
    disc = T * T / 4 - D
    if disc > 0:
        r = math.sqrt(disc)
        return np.diag([T / 2 + r, T / 2 - r])
    b = math.sqrt(-disc)
    return np.array([[T / 2, -b], [b, T / 2]])


def kind(T, D):
    if D < 0:
        return "saddle"
    side = "stable " if T < 0 else "unstable "
    if T * T / 4 - D > 0:
        return side + "node"
    return "center" if T == 0 else side + "focus"


for name, (T, D) in PLACES:
    A = matrix(T, D)
    assert abs(np.trace(A) - T) < 1e-12 and abs(np.linalg.det(A) - D) < 1e-12
    assert kind(T, D) == name, name

RX, RY = 0.5, 0.72      # half sizes of a small square in the units of T and D
P = np.array([[1.0, 0.45], [0.25, 1.0]])   # a change of basis, so that the eigenlines are not the axes
PI = np.linalg.inv(P)


def mini(c, A, at):
    """The portrait of x' = P A P^{-1} x in [-1, 1]^2, with time scaled by the largest eigenvalue, drawn in the
    small square at `at`."""
    B = P @ A @ PI / max(abs(np.linalg.eigvals(A)))
    box = (at[0] - RX, at[0] + RX, at[1] - RY, at[1] + RY)
    tr, det = float(np.trace(B)), float(np.linalg.det(B))
    rev = False
    if det < 0:
        w, V = np.linalg.eig(B)
        vu, vs = V[:, int(np.argmax(w))].real, V[:, int(np.argmin(w))].real
        starts = [sg * 1.5 * vs + e * vu for sg in (1, -1) for e in (0.03, -0.03, 0.25, -0.25)]
        M, t1 = B, 6.0 / float(min(abs(w)))
    elif abs(tr) < 1e-12:
        starts = [(s, 0.0) for s in (0.3, 0.55, 0.8)]
        M, t1 = B, 2 * math.pi / float(max(np.linalg.eigvals(B).imag))
    else:
        rev = tr > 0
        M = -B if rev else B
        starts = inflow_starts(M, (-1, 1, -1, 1), k=3)
        t1 = 8.0 / float(min(abs(np.linalg.eigvals(B))))
    c.rounded_rect(box[0], box[2], box[1], box[3], 0.05, color="light", width=style.GRID, fill="white")
    for p in starts:
        pts = linear_orbit(M, p, 0.0, t1, 400)
        if rev:
            pts = pts[::-1]
        mapped = [(at[0] + RX * x, at[1] + RY * y) for x, y in pts]
        draw_orbit(c, mapped, box, at=0.5, color="ink", width=0.5)
    c.point(at, color="ink", r=1.0)


ALT = ("A plane with the trace T across and the determinant D up. An upward parabola D = T^2/4 touches the origin. "
       "Six small phase portraits: a saddle below the T axis; a stable node and an unstable node below the parabola "
       "on the left and the right; a stable spiral and an unstable spiral inside the parabola on the left and the "
       "right; and closed ellipses, a center, on the positive D axis.")
H_IN = 3.3


@figure("n4-lsys-trace-det", size=(FULL, H_IN), aspect="auto", alt=ALT)
def trace_det(c):
    c.view(-4.6, 4.9, -2.4, 6.3)
    c.axes(-4.3, 4.3, -2.2, 5.9, xlabel="T", ylabel="D", xticks=[-4, -2, 2, 4], yticks=[-2, 2, 4])
    c.curve([(t, t * t / 4) for t in np.linspace(-4.3, 4.3, 200) if t * t / 4 <= 5.9], color="accent", width=1.2)
    c.segment((0, 0), (0, 5.9), color="accent", width=1.2)
    for name, at in PLACES:
        mini(c, matrix(*at), at)
        pos = "below" if name != "center" else "right"
        side = (at[0], at[1] - RY) if pos == "below" else (at[0] + RX, at[1])
        c.text(side, name, pos=pos, size="footnotesize")
