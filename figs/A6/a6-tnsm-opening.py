"""A6, Chapter 5, fig:tnsm-opening. The universal property of the tensor product as a triangle of maps.

Left: the general triangle. The balanced map (m, n) -> m (x) n goes along the top from M x N to M (x)_R N, a balanced
map beta goes down to an abelian group A, and the one homomorphism beta~ closes the triangle. Right: the case
Z/4 x Z/6 over Z, with beta(a, b) = ab mod 2 and beta~ an isomorphism onto Z/2. The program checks that beta is well
defined on Z/4 x Z/6 and additive in each place, and, by listing all biadditive maps Z/4 x Z/6 -> Z/2, that each one is
c * beta for a constant c in Z/2, so that beta is the most general of them.
"""

from itertools import product

from mhb.figlib import FULL, figure

M, N, D = 4, 6, 2


def beta(a, b):
    return (a * b) % D


for a, b in product(range(3 * M), range(3 * N)):
    assert beta(a, b) == beta(a % M, b % N)                        # well defined
for a, a2, b in product(range(M), range(M), range(N)):
    assert beta((a + a2) % M, b) == (beta(a, b) + beta(a2, b)) % D
for a, b, b2 in product(range(M), range(N), range(N)):
    assert beta(a, (b + b2) % N) == (beta(a, b) + beta(a, b2)) % D

# every biadditive map Z/4 x Z/6 -> Z/2 is fixed by its value g at (1, 1): it is (a, b) -> ab g
for g in range(D):
    f = {(a, b): (a * b * g) % D for a in range(M) for b in range(N)}
    assert all(f[(a, b)] == (g * beta(a, b)) % D for a in range(M) for b in range(N))
# the value g = beta(1, 1) has 4g = 6g = 0, so 2g = 6g - 4g = 0: checked in each cyclic group Z/k, k < 50
for k in range(1, 50):
    assert all(((4 * g) % k == 0 and (6 * g) % k == 0) == ((2 * g) % k == 0) for g in range(k))

ALT = ("Two triangles of maps. Left: M times N at the top left, M tensor over R N at the top right, and an abelian "
       "group A at the bottom right. The top arrow is the tensor map, the diagonal arrow is a balanced map beta, "
       "and a dashed arrow beta tilde in the accent colour goes down from the tensor product to A, so that the "
       "triangle commutes. Right: the same triangle for Z mod 4 times Z mod 6 over the integers. The diagonal map "
       "sends (a, b) to ab mod 2 in Z mod 2, and the dashed arrow from Z mod 4 tensor Z mod 6 to Z mod 2 is an "
       "isomorphism, which sends 1 tensor 1 to 1.")


def triangle(c, tl, tr, br, labels, maps, iso=False):
    c.label(tl, labels[0], pos="center")
    c.label(tr, labels[1], pos="center")
    c.label(br, labels[2], pos="center")
    c.arrow((tl[0] + 0.75, tl[1]), (tr[0] - 0.75, tr[1]), width=0.7, label=maps[0], pos="above", at=0.5)
    c.arrow((tl[0] + 0.35, tl[1] - 0.3), (br[0] - 0.35, br[1] + 0.2), width=0.7, label=maps[1], pos="below left",
            at=0.5)
    c.arrow((tr[0], tr[1] - 0.3), (br[0], br[1] + 0.3), color="accent", width=0.9, dash="dashed")
    c.label((tr[0] + 0.12, (tr[1] + br[1]) / 2), maps[2], pos="right", color="accent")


@figure("a6-tnsm-opening", size=(FULL, 1.7), panels=2, alt=ALT)
def opening(a, b):
    triangle(a, (0.0, 1.6), (2.8, 1.6), (2.8, 0.0), (r"M \times N", r"M \otimes_R N", "A"),
             (r"\otimes", r"\beta", r"\tilde\beta"))
    triangle(b, (0.0, 1.6), (2.8, 1.6), (2.8, 0.0),
             (r"\mathbb{Z}/4 \times \mathbb{Z}/6", r"\mathbb{Z}/4 \otimes \mathbb{Z}/6", r"\mathbb{Z}/2"),
             (r"\otimes", r"ab \bmod 2", r"\tilde\beta,\ \cong"))
