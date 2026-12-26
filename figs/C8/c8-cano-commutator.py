"""C8, Chapter 8, fig:cano-commutator. The gap of four Hamiltonian flows.

f = p^2/2 has the flow (q + sp, p) and g = -cos q has the flow (q, p - s sin q). The order is X_f, X_g, X_{-f}, X_{-g}
from (1, 0.8). The program asserts that the gap is s^2 (sin q, -p cos q) = -s^2 X_{f,g} up to a term of order s^3.
"""

import math

import numpy as np

from mhb.figlib import figure, style

Z = (1.0, 0.8)


def legs(s):
    q, p = Z
    out = [(q, p)]
    q = q + s * p
    out.append((q, p))
    p = p - s * math.sin(q)
    out.append((q, p))
    q = q - s * p
    out.append((q, p))
    p = p + s * math.sin(q)
    out.append((q, p))
    return out


def gap(s):
    return (np.array(legs(s)[-1]) - Z) / s**2


LIMIT = np.array([math.sin(Z[0]), -Z[1] * math.cos(Z[0])])
assert np.allclose(LIMIT, (0.841471, -0.432242), atol=1e-6)
for s in (1e-1, 1e-2, 1e-3):
    assert np.linalg.norm(gap(s) - LIMIT) < 1.2 * s
SS = (0.5, 0.4, 0.3, 0.2, 0.1)

ALT = ("Left: four arrows from a point: to the right, down, back to the left and up. The end lies to the right of "
       "the start, a little below the first arrow. Right: an arrow from the origin to the right and down, and five "
       "points that approach its tip from above as the time s gets smaller.")


@figure("c8-cano-commutator", size=(5.2, 2.4), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def commutator(a, b):
    P = legs(0.5)
    a.view(0.82, 1.6, 0.18, 0.95)
    for k, (name, pos) in enumerate(((r"X_f", "above"), (r"X_g", "right"), (r"X_{-f}", "below"),
                                     (r"X_{-g}", "left"))):
        a.arrow(P[k], P[k + 1], color="ink", width=style.VECTOR)
        a.label(tuple((np.array(P[k]) + P[k + 1]) / 2), name, pos=pos, gap=3)
    a.point(P[0], "(1, 0.8)", pos="above", r=2.2)
    a.point(P[4], color="accent", r=2.6)

    b.view(-0.12, 1.5, -0.62, 0.2)
    b.axes(0, 1.35, -0.5, 0.05, xlabel="q", ylabel="p", xticks=(0.5, 1), yticks=(-0.5,), over=0.08, zero="",
           bare=("x1",))
    b.arrow((0, 0), tuple(LIMIT), color="ink", width=style.CURVE)
    b.label((0.42, -0.24), r"-X_{\{f, g\}}", pos="below left", gap=2)
    for s in SS:
        b.point(tuple(gap(s)), color="accent", r=2.0)
    b.label(tuple(gap(0.5)), "s = 0.5", pos="right", size="footnotesize", gap=4)
    b.label(tuple(gap(0.1)), "s = 0.1", pos="right", size="footnotesize", gap=4)
