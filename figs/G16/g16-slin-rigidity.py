"""G16, Chapter 1, fig:slin-rigidity. The two bases in the proof of the theorem of linear rigidity, for n = 1.

T = P^T has the determinant 0.36 = lambda^2 with lambda = 3/5. The program asserts that u, v have the value 1, that
Tu, Tv have the value lambda^2, and that N = A^T P (A'^T)^{-1} is lambda times the identity, as in the proof.
"""

import numpy as np

from mhb.figlib import figure

LAM = 0.6
T = np.array([[0.8, 0.3], [-0.2, 0.375]])
P = T.T
u, v = np.array([1.2, 0.2]), np.array([0.1, 0.85])


def omega(a, b):
    return a[0] * b[1] - a[1] * b[0]


assert abs(omega(u, v) - 1) < 1e-12 and abs(omega(T @ u, T @ v) - LAM ** 2) < 1e-12
A, A1 = np.array([u, v]).T, np.array([T @ u / LAM, T @ v / LAM]).T
assert abs(np.linalg.det(A1) - 1) < 1e-12
assert np.max(abs(A.T @ P @ np.linalg.inv(A1.T) - LAM * np.eye(2))) < 1e-12

ALT = ("Three panels. The first has a parallelogram with the sides u and v. The second has a small shaded "
       "parallelogram inside a larger one of the same shape. The third has a shaded disc inside a dashed unit circle, "
       "with arrows from the circle to the disc.")


@figure("g16-slin-rigidity", size=(5.3, 1.9), panels=3, alt=ALT, ratios=(1.0, 1.35, 1.35))
def rigidity(a, b, c):
    o = np.zeros(2)
    a.region([o, u, u + v, v], color="accent", k=0.8)
    a.path([u, u + v, v], color="accent", width=0.8)
    a.arrow(o, u, label="u", pos="below right")
    a.arrow(o, v, label="v", pos="above left")
    a.text((u + v) / 2, "$1$")
    s, t = T @ u, T @ v
    b.region([o, s / LAM, (s + t) / LAM, t / LAM], color="accent", k=0.9)
    b.region([o, s, s + t, t], color="accent", k=0.65)
    b.path([s / LAM, (s + t) / LAM, t / LAM], color="accent", width=0.8)
    b.path([s, s + t, t], color="accent", width=0.8)
    b.arrow(o, s / LAM, label=r"Tu/\lambda", pos="below")
    b.arrow(o, t / LAM, label=r"Tv/\lambda", pos="above")
    b.arrow(o, s, label="Tu", pos="below", color="accent")
    b.arrow(o, t, color="accent")
    b.label(t, "Tv", pos="left", color="accent", gap=6)
    b.text((s + t) / 2, r"$\lambda^2$", size="footnotesize")
    c.view(-1.25, 1.55, -1.2, 1.55)
    c.axes(-1.15, 1.15, -1.15, 1.15, xlabel="q_1", ylabel="p_1", xticks=(), yticks=(), over=0.2, zero="")
    c.circle((0, 0), 1, color="ink", dash="dashed", width=0.8)
    c.circle((0, 0), LAM, color="accent", width=1.2, fill="accent!20!white", layer=0)
    for x in np.radians((45, 135, 225, 315)):
        e = np.array([np.cos(x), np.sin(x)])
        c.arrow(0.97 * e, (LAM + 0.03) * e, color="ink")
    c.segment((0, 0), (LAM * np.cos(0.35), LAM * np.sin(0.35)), color="accent", width=0.8)
    c.label((0.33, 0.12), r"\lambda", pos="above", color="accent", size="footnotesize")
