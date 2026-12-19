"""A4, Chapter 10, fig:canf-field-change. The real matrix A = [[1, -1], [1, 1]] over R and over C.

(a) A = sqrt(2) times the rotation by 45 degrees, so it maps e1 to (1, 1) and e2 to (-1, 1), and no line through 0 is
mapped to itself. (b) chi_A = x^2 - 2x + 2 has the roots 1 + i and 1 - i. The method: the program checks that
A^T A = 2I and det A = 2, so A / sqrt(2) is a rotation, that the angle from w to Aw is 45 degrees for several w,
that chi_A has a negative discriminant, and that numpy finds the eigenvalues 1 + i and 1 - i.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

A = np.array([[1, -1], [1, 1]])
assert (A.T @ A == 2 * np.eye(2, dtype=int)).all() and round(np.linalg.det(A)) == 2
assert [round(a) for a in np.poly(A)] == [1, -2, 2] and (-2) ** 2 - 4 * 2 < 0
EIG = sorted(np.linalg.eigvals(A), key=lambda z: -z.imag)
assert np.allclose(EIG, [1 + 1j, 1 - 1j])
WS = [np.array([np.cos(t), np.sin(t)]) for t in (0, np.pi / 2)]
for w in WS:
    aw = A @ w
    assert np.isclose(np.dot(w, aw) / np.linalg.norm(aw), np.cos(np.pi / 4))
    assert w[0] * aw[1] - w[1] * aw[0] > 0                    # a turn to the left

ALT = ("Two panels. Left: the plane with its axes, the unit circle, and a dashed circle of radius root 2. Two arrows "
       "e1 and e2 on the unit circle, and their images A e1 = (1, 1) and A e2 = (-1, 1) on the larger circle, each "
       "turned 45 degrees to the left. Right: the complex plane with the points 1 + i and 1 - i, mirror images "
       "across the real axis.")


@figure("a4-canf-field-change", size=(FULL, 2.3), panels=2, alt=ALT)
def field_change(c1, c2):
    c1.axes(-1.7, 1.7, -1.5, 1.7, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    c1.circle((0, 0), 1, color="muted", width=style.CONSTR)
    c1.circle((0, 0), np.sqrt(2), color="muted", width=style.CONSTR, dash="dashed")
    for w, name, img, pos in zip(WS, ["e_1", "e_2"], ["Ae_1", "Ae_2"], ["below right", "above left"]):
        c1.arrow((0, 0), tuple(w), color="ink", label=name, pos=pos)
        c1.arrow((0, 0), tuple(A @ w), color="accent")
        c1.label(tuple(A @ w), img, pos="above right" if w[0] > 0.5 else "above left", color="accent", gap=4)
    c1.caption = r"$\text{over } \mathbb{R}$"
    c2.axes(-0.6, 1.8, -1.5, 1.5, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(1,), yticks=(-1, 1))
    for z, name, pos in zip(EIG, ["1 + i", "1 - i"], ["right", "right"]):
        c2.segment((0, 0), (z.real, z.imag), color="muted", width=style.CONSTR, dash="dashed")
        c2.point((z.real, z.imag), color="accent")
        c2.label((z.real, z.imag), name, pos=pos, size="footnotesize")
    c2.caption = r"$\text{over } \mathbb{C}$"
