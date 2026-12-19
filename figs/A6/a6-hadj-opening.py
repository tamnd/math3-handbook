"""A6, Chapter 6, fig:hadj-opening. The tensor-Hom adjunction as two rows of maps joined by Phi.

Left: the general case. The top row is a map f: M (x)_R N -> P, the bottom row the map Phi(f): N -> Hom_S(M, P), and
a two-headed arrow joins them, with Phi(f)(n) = (m -> f(m (x) n)). Right: M = Z/4, N = Z/6, P = Q/Z over Z. The top
map is a (x) b -> ab/2 and the bottom one b -> (a -> ab/2). The program checks with fractions that ab/2 mod 1 is well
defined on Z/4 x Z/6 and additive in each place, and it counts both groups of maps by brute force: the homomorphisms
Z/2 = Z/4 (x) Z/6 -> Q/Z and Z/6 -> Hom(Z/4, Q/Z) = Z/4 are 2 each.
"""

from fractions import Fraction as Fr
from itertools import product

from mhb.figlib import FULL, figure

M, N = 4, 6


def beta(a, b):
    return Fr(a * b, 2) % 1


for a, b in product(range(3 * M), range(3 * N)):
    assert beta(a, b) == beta(a % M, b % N)
for a, a2, b in product(range(M), range(M), range(N)):
    assert beta(a + a2, b) == (beta(a, b) + beta(a2, b)) % 1
for a, b, b2 in product(range(M), range(N), range(N)):
    assert beta(a, b + b2) == (beta(a, b) + beta(a, b2)) % 1
# maps Z/2 -> Q/Z: images y = k/24 with 2y = 0
assert len([k for k in range(24) if Fr(2 * k, 24) % 1 == 0]) == 2
# Hom(Z/4, Q/Z) = {a -> ja/4} = Z/4; maps Z/6 -> Z/4: images y with 6y = 0 mod 4
assert len([y for y in range(4) if (6 * y) % 4 == 0]) == 2
assert beta(1, 1) == Fr(1, 2)

ALT = ("Two panels, each with two rows of maps. Left: the top row is f from M tensor over R N to P, and the bottom "
       "row is Phi of f from N to Hom over S of M and P. A two-headed arrow in the accent colour joins the rows, "
       "with the rule Phi of f of n is the map m to f of m tensor n. Right: the case Z mod 4, Z mod 6 and Q mod Z. "
       "The top row is a tensor b to ab over 2, and the bottom row sends b to the map a to ab over 2. Under each "
       "row: both groups of maps are Z mod 2.")


def rows(c, top, bottom, rule, foot):
    c.label((0.0, 1.5), top[0], pos="center")
    c.label((2.6, 1.5), top[1], pos="center")
    c.arrow((0.75, 1.5), (2.2, 1.5), width=0.7, label=top[2], pos="above", at=0.5)
    c.label((0.0, 0.0), bottom[0], pos="center")
    c.label((2.6, 0.0), bottom[1], pos="center")
    c.arrow((0.35, 0.0), (1.85, 0.0), width=0.7, label=bottom[2], pos="above", at=0.5)
    c.arrow((1.3, 1.2), (1.3, 0.3), color="accent", width=0.9, both=True)
    c.label((1.45, 0.75), rule, pos="right", color="accent", size="scriptsize")
    c.label((1.3, -0.65), foot, pos="center", size="scriptsize", color="muted")


@figure("a6-hadj-opening", size=(FULL, 1.9), panels=2, alt=ALT)
def opening(a, b):
    rows(a, (r"M \otimes_R N", "P", "f"), ("N", r"\operatorname{Hom}_S(M, P)", r"\Phi(f)"),
         r"\Phi(f)(n) = f(- \otimes n)", r"f \leftrightarrow \Phi(f)")
    rows(b, (r"\mathbb{Z}/4 \otimes \mathbb{Z}/6", r"\mathbb{Q}/\mathbb{Z}", r"a \otimes b \mapsto \tfrac{ab}{2}"),
         (r"\mathbb{Z}/6", r"\operatorname{Hom}(\mathbb{Z}/4, \mathbb{Q}/\mathbb{Z})", r"b \mapsto (a \mapsto \tfrac{ab}{2})"),
         r"\Phi", r"\text{both groups of maps are } \mathbb{Z}/2")
