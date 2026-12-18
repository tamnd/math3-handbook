"""F6, Chapter 3, fig:eqv-dual-vect. The dual space reverses the arrows.

Top: T: V → W. Middle: the dual T': W^* → V^*, which goes the other way. Bottom: T'': V^{**} → W^{**}, with the
evaluation maps E_V and E_W in the accent colour. Over the field with two elements, with V = K^2 and W = K^3, a
functional is a row vector and T' sends φ to φ ∘ T. The program checks that T ↦ T' is a bijection between the 64
linear maps V → W and the 64 linear maps W^* → V^*, and that T''(E_V(v)) = E_W(T(v)) for every T and v, by testing
both functionals on every φ in W^*.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def vectors(n):
    return list(product((0, 1), repeat=n))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v)) % 2


def apply(T, v):
    """T is a tuple of rows."""
    return tuple(dot(row, v) for row in T)


def matrices(rows, cols):
    return [tuple(zip(*[iter(e)] * cols)) for e in product((0, 1), repeat=rows * cols)]


def dual(T):
    """The matrix of φ ↦ φ ∘ T in the dual bases: the transpose."""
    return tuple(zip(*T))


maps_VW = matrices(3, 2)
duals = {dual(T) for T in maps_VW}
assert len(maps_VW) == 64 and duals == set(matrices(2, 3))
for T in maps_VW:
    for phi in vectors(3):
        assert all(dot(phi, apply(T, v)) == dot(apply(dual(T), phi), v) for v in vectors(2))
    for v in vectors(2):
        ev_v = lambda psi, v=v: dot(psi, v)                       # E_V(v), a functional on V^*
        T2 = lambda xi, T=T: (lambda phi: xi(apply(dual(T), phi)))  # T''(ξ) = ξ ∘ T'
        lhs, rhs = T2(ev_v), (lambda phi, T=T, v=v: dot(phi, apply(T, v)))
        assert all(lhs(phi) == rhs(phi) for phi in vectors(3))

ALT = ("Three rows. Top: V to W by T. Middle: W star to V star by T prime, pointing left. Bottom: V double star to W "
       "double star by T double prime. Bent arrows E V and E W in the accent colour go from V down to V double star "
       "and from W down to W double star.")


@figure("f6-eqv-dual-vect", size=(FULL, 1.9), alt=ALT)
def dual_vect(c):
    d = Diagram(c)
    d.obj("V", (0.0, 2.0))
    d.obj("W", (2.4, 2.0))
    d.obj("V*", (0.0, 1.0), "V^{*}")
    d.obj("W*", (2.4, 1.0), "W^{*}")
    d.obj("V**", (0.0, 0.0), "V^{**}")
    d.obj("W**", (2.4, 0.0), "W^{**}")
    d.arr("V", "W", "T")
    d.arr("W*", "V*", "T'", side="right")
    d.arr("V**", "W**", "T''", side="right")
    d.arr("V", "V**", "E_V", side="right", bend=-0.3, color="accent")
    d.arr("W", "W**", "E_W", side="left", bend=0.3, color="accent")
