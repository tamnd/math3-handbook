"""A7, Chapter 12, fig:flt-ideal-criterion. The map mu_I, and its kernel for A = Z, I = (2), M = Z/2.

The ideal (2) is free with the generator 2, so (2) tensor Z/n is Z/n with the generator 2 tensor 1, and mu sends the
class of j to 2j. The program computes the kernel for all n up to 12 and checks that it is trivial exactly for odd n,
and that it is everything for n = 2.
"""

from mhb.figlib import WIDE, figure


def kernel(n):
    """The j in Z/n with mu(j (2 tensor 1)) = 2j = 0 in Z/n."""
    return [j for j in range(n) if 2 * j % n == 0]


for n in range(1, 13):
    assert (len(kernel(n)) == 1) == (n % 2 == 1)
assert kernel(2) == [0, 1]

ALT = ("Two rows of modules. The upper row is I tensor M, A tensor M and M, with an arrow from the first to the second and "
       "an isomorphism from the second to the third; a curved arrow named mu from the first to the third runs above. The lower "
       "row is (2) tensor Z/2, Z tensor Z/2 and Z/2, with the same arrows. In it the element 2 tensor 1 goes to 2 "
       "tensor 1 and then to 0, drawn in a third row.")

X = (0.0, 3.2, 6.0)


@figure("a7-flt-ideal-criterion", size=(WIDE * 0.8, 1.9), alt=ALT)
def criterion(c):
    rows = ((2.2, (r"I \otimes_A M", r"A \otimes_A M", "M")),
            (1.0, (r"(2) \otimes \mathbb{Z}/2", r"\mathbb{Z} \otimes \mathbb{Z}/2", r"\mathbb{Z}/2")))
    for y, names in rows:
        for x, name in zip(X, names):
            c.label((x, y), name, pos="center")
        c.arrow((X[0] + 0.85, y), (X[1] - 0.8, y), color="ink", width=0.8)
        c.arrow((X[1] + 0.8, y), (X[2] - 0.5, y), color="ink", width=0.8)
        c.label(((X[1] + X[2]) / 2 + 0.15, y), r"\cong", pos="above", size="footnotesize")
    y = rows[0][0]
    c.path([(X[0], y + 0.3), (X[0], y + 0.6), (X[2], y + 0.6)], color="accent", width=1.0)
    c.arrow((X[2], y + 0.6), (X[2], y + 0.3), color="accent", width=1.0)
    c.label((X[1], y + 0.6), r"\mu_I", pos="above", color="accent")
    y = 0.45
    for x, name in zip(X, (r"2 \otimes 1 \neq 0", r"2 \otimes 1 = 1 \otimes 2 = 0", "0")):
        c.label((x, y), name, pos="center", size="footnotesize", color="accent")
    for a, b in (((X[0] + 0.9, y), (X[1] - 1.35, y)), ((X[1] + 1.35, y), (X[2] - 0.25, y))):
        c.arrow(a, b, color="accent", width=0.7)
