"""A2, Chapter 8, fig:cip-c2-vector. A vector of C^2 drawn as two arrows, one in the plane of each entry.

The vector is z = (1 + i, 1 + 2i) of Section 8.1. Panel (a) is the complex plane of the first entry, with z_1 = 1 + i
and i z_1 = -1 + i; panel (b) is the plane of the second entry, with z_2 = 1 + 2i and i z_2 = -2 + i. The length of z is
sqrt(|z_1|^2 + |z_2|^2) = sqrt 7. Multiplication by i turns both arrows a quarter turn and keeps the length. The
method: the program checks |z|^2 = 7, |iz| = |z|, <z, iz> = i |z|^2 for the inner product linear in the second slot,
and that the real dot product of z and iz, read as vectors of R^4, is 0.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

z = np.array([1 + 1j, 1 + 2j])
iz = 1j * z
assert np.isclose(np.vdot(z, z).real, 7)
assert np.isclose(np.linalg.norm(iz), np.linalg.norm(z))
assert np.isclose(np.vdot(z, iz), 7j)                       # np.vdot conjugates its first argument
r4 = lambda w: np.concatenate([w.real, w.imag])
assert np.isclose(r4(z) @ r4(iz), 0)

ALT = ("Two complex planes side by side, each with a real and an imaginary axis. Left: an arrow from 0 to 1 + i, "
       "and a dashed arrow from 0 to -1 + i, a quarter turn further. Right: an arrow from 0 to 1 + 2i, and a dashed "
       "arrow from 0 to -2 + i, a quarter turn further.")

ENTRIES = [("z_1", "iz_1", z[0], "the first entry"), ("z_2", "iz_2", z[1], "the second entry")]


@figure("a2-cip-c2-vector", size=(FULL, 2.2), panels=2, alt=ALT)
def c2_vector(*cvs):
    for cv, (name, iname, w, cap) in zip(cvs, ENTRIES):
        cv.view(-2.6, 2.6, -0.6, 2.6)
        cv.axes(-2.3, 2.2, -0.3, 2.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, -1, 1, 2],
                yticks=[1, 2], zero="")
        cv.arrow((0, 0), (w.real, w.imag), color="accent", width=style.CURVE)
        cv.label((w.real, w.imag), name + (" = 1 + i" if name == "z_1" else " = 1 + 2i"), pos="right", color="accent")
        v = 1j * w
        cv.arrow((0, 0), (v.real, v.imag), color="ink", dash="dashed")
        cv.label((v.real, v.imag), iname, pos="above left")
        cv.caption = cap
