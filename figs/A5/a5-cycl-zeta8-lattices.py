"""A5, Chapter 7, fig:cycl-zeta8-lattices. The subgroups of (Z/8)^x beside the subfields of Q(zeta_8).

(Z/8)^x = {1, 3, 5, 7} and every element squares to 1, so it is a Klein four group with three subgroups of order
2. With zeta = (1 + i)/sqrt 2, sigma_7 fixes zeta + zeta^7 = sqrt 2, sigma_5 fixes zeta^2 = i and sigma_3 fixes
zeta + zeta^3 = sqrt(-2). As in fig:cycl-zeta7-lattices each subgroup stands where its fixed field stands, so the
whole group is at the bottom with Q. The program checks the group and the three fixed numbers.
"""

import cmath
import math

from mhb.figlib import figure

U = [a for a in range(8) if math.gcd(a, 8) == 1]
assert U == [1, 3, 5, 7] and all(a * a % 8 == 1 for a in U)
Z = cmath.exp(2j * math.pi / 8)


def sigma(a, coeffs):  # apply sigma_a to sum c_k zeta^k
    return sum(c * Z ** (a * k % 8) for k, c in coeffs.items())


FIXED = {7: ({1: 1, 7: 1}, math.sqrt(2)), 5: ({2: 1}, 1j), 3: ({1: 1, 3: 1}, 1j * math.sqrt(2))}
for a, (coeffs, value) in FIXED.items():
    assert abs(sigma(1, coeffs) - value) < 1e-12 and abs(sigma(a, coeffs) - value) < 1e-12
    for b in U:
        if b not in (1, a):
            assert abs(sigma(b, coeffs) - value) > 0.1  # the other elements move it

NODES = {
    "G": ((0.0, 0.0), r"\{1, 3, 5, 7\}", r"\mathbb{Q}", 0.68),
    7: ((-1.1, 1.0), r"\{1, 7\}", r"\mathbb{Q}(\sqrt 2)", 0.48),
    5: ((0.0, 1.0), r"\{1, 5\}", r"\mathbb{Q}(i)", 0.48),
    3: ((1.1, 1.0), r"\{1, 3\}", r"\mathbb{Q}(\sqrt{-2})", 0.52),
    1: ((0.0, 2.0), r"\{1\}", r"\mathbb{Q}(\zeta_8)", 0.48),
}
EDGES = [("G", 7), ("G", 5), ("G", 3), (7, 1), (5, 1), (3, 1)]

ALT = ("Two diagrams of the same shape side by side. Left: the group 1, 3, 5, 7 at the bottom, the three subgroups "
       "1, 7 and 1, 5 and 1, 3 in the middle row, and the trivial subgroup at the top. Right: in the same places Q "
       "at the bottom, Q of root 2, Q of i and Q of root minus 2 in the middle, and Q of zeta 8 at the top. Each "
       "middle node is joined to the bottom and to the top.")


def draw(c, which):
    for p, q in EDGES:
        c.segment(NODES[p][0], NODES[q][0], color="ink", width=0.6)
    for key, ((x, y), grp, fld, w) in NODES.items():
        c.rounded_rect(x - w, y - 0.22, x + w, y + 0.22, 0.08, color="ink", width=0.6, fill="white")
        c.label((x, y), grp if which == 0 else fld, pos="center", size="footnotesize")
    c.view(-1.75, 1.75, -0.4, 2.4)


@figure("a5-cycl-zeta8-lattices", size=(5.1, 1.9), panels=2, share=True, alt=ALT)
def lattices(a, b):
    draw(a, 0)
    draw(b, 1)
