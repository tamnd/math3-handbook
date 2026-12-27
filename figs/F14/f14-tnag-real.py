"""F14, Chapter 11, fig:tnag-real. The semilinear map J in degree 0 and in degree 1.

The program checks J^2 = 1 for the conjugation, J^2 = -1 for J(a, b) = (-conj b, conj a), that J is semilinear, and that v
and Jv are independent over C.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

J = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])])
rng = np.random.default_rng(1)
v0 = rng.integers(-5, 6, 2) + 1j * rng.integers(-5, 6, 2)
z0 = 2 - 3j
assert (J(J(v0)) == -v0).all() and (J(z0 * v0) == np.conj(z0) * J(v0)).all()
(a, b), (c, d) = v0, J(v0)
assert a * d - b * c == np.sum((v0 * np.conj(v0)).real) > 0
assert np.conj(np.conj(z0)) == z0

ALT = ("Left, with the name degree 0: a plane with a horizontal line of the vectors with Jv = v. A point z above the line and "
       "a point Jz below it are mirror images, and an arrow with two heads joins them. Right, with the name degree 1: four "
       "points on a circle, v on the right, Jv above, -v on the left and -Jv below. Arrows J go from each point to the next "
       "one around the circle. A horizontal line through v and -v has the name C v, and a vertical line through Jv and -Jv has "
       "the name C Jv.")


@figure("f14-tnag-real", size=(FULL, 2.4), alt=ALT)
def real(a):
    a.label((0, 2.1), r"\text{degree } 0, \quad J^2 = 1", pos="center", size="small")
    a.path([(-1.8, 0), (1.8, 0)], color="accent", width=style.CURVE)
    a.label((1.8, 0), "Jv = v", pos="right", size="footnotesize", color="accent")
    z = np.array([0.7, 1.0])
    a.path([z - (0, 0.12), (0.7, -0.88)], color="ink", width=style.VECTOR, arrow="<->")
    a.label((0.7, 0.45), "J", pos="left", size="small")
    a.point(z, color="ink", r=2.2)
    a.point((0.7, -1.0), color="ink", r=2.2)
    a.label(z, "z", pos="above right", size="small")
    a.label((0.7, -1.0), "Jz", pos="below right", size="small")
    c = np.array([7.2, 0.0])
    a.label((7.2, 2.1), r"\text{degree } 1, \quad J^2 = -1", pos="center", size="small")
    a.path([c - (2.0, 0), c + (2.0, 0)], color="light", width=style.VECTOR)
    a.path([c - (0, 1.55), c + (0, 1.55)], color="light", width=style.VECTOR)
    a.label(c + (2.0, 0), r"\mathbb{C} v", pos="right", size="footnotesize", color="muted")
    a.label(c + (0, -1.55), r"\mathbb{C} Jv", pos="below", size="footnotesize", color="muted")
    for k, (name, pos) in enumerate((("v", "below right"), ("Jv", "above right"), ("-v", "above left"), ("-Jv", "below left"))):
        t0 = k * np.pi / 2
        p = lambda t: c + 1.1 * np.array([np.cos(t), np.sin(t)])
        a.path([p(t) for t in np.linspace(t0 + 0.13, t0 + np.pi / 2 - 0.13, 30)], color="accent", width=style.VECTOR,
               arrow="->", smooth=True)
        a.label(p(t0 + np.pi / 4), "J", pos=45 + 90 * k, size="footnotesize", color="accent")
        a.point(p(t0), color="ink", r=2.2)
        a.label(p(t0), name, pos=pos, size="small")
