"""G7, Chapter 3, fig:mrat-veronese. The six monomials of degree 2 in x, y, z in a triangle, placed by their exponents.

The program finds the equations: two different pairs of monomials with the same product. There are six of them, and they
include the two marked ones.
"""

import itertools

import numpy as np

from mhb.figlib import figure, style

MONO = {"x^2": (2, 0, 0), "xy": (1, 1, 0), "y^2": (0, 2, 0), "xz": (1, 0, 1), "yz": (0, 1, 1), "z^2": (0, 0, 2)}
PAIRS = list(itertools.combinations_with_replacement(MONO, 2))
total = lambda p: tuple(np.add(MONO[p[0]], MONO[p[1]]))
EQ = [(p, q) for p, q in itertools.combinations(PAIRS, 2) if total(p) == total(q)]
assert len(EQ) == 6
assert (("x^2", "y^2"), ("xy", "xy")) in EQ and (("xy", "z^2"), ("xz", "yz")) in EQ
CORNER = np.array([(-2.0, 0.0), (2.0, 0.0), (0.0, 3.2)])          # x^2, y^2, z^2
AT = {m: np.array(e) @ CORNER / 2 for m, e in MONO.items()}
assert np.allclose(AT["x^2"] + AT["y^2"], 2 * AT["xy"]) and np.allclose(AT["xz"] + AT["yz"], AT["xy"] + AT["z^2"])

ALT = ("A triangle with x^2, y^2 and z^2 at its corners and xy, xz, yz at the middles of its sides. The side from x^2 to y^2 is "
       "thick, with xy in its middle. Two thick segments cross in the middle of the triangle, one from xz to yz and one "
       "from xy to z^2.")


@figure("g7-mrat-veronese", size=(2.6, 2.1), alt=ALT)
def veronese(c):
    def join(p, q, **kw):
        p, q = AT[p], AT[q]
        u = (q - p) / np.linalg.norm(q - p)
        r = lambda v: 0.26 if abs(v[0]) > 0.5 else 0.22
        c.segment(p + r(u) * u, q - r(u) * u, **kw)
    for m in ("xz", "yz"):
        for corner in ("x^2" if m == "xz" else "y^2", "z^2"):
            join(m, corner, color="light", width=0.6)
    join("x^2", "xy", color="accent", width=style.CURVE)
    join("xy", "y^2", color="accent", width=style.CURVE)
    join("xz", "yz", color="ink", width=style.VECTOR)
    join("xy", "z^2", color="ink", width=style.VECTOR)
    c.point((AT["xz"] + AT["yz"]) / 2, color="ink", r=1.4)
    for m, p in AT.items():
        c.label(p, m, pos="center")
