"""A5, Chapter 10, fig:cgal-frobenius. How x^3 - 2 factors modulo 31, 5 and 7, and the permutation of the three
roots that Frobenius makes in each case.

Modulo 31 the cube roots of 2 are 4, 20 and 7, so Frobenius fixes every root. Modulo 5 the only root is 3 and
x^3 - 2 = (x - 3)(x^2 + 3x + 4), so Frobenius fixes one root and swaps two. Modulo 7 there is no root, the cubic is
irreducible and Frobenius moves the roots in a 3-cycle. The program finds the roots by search and checks the
factorization modulo 5 by multiplying out.
"""

from mhb.figlib import figure


def roots(p):
    return [x for x in range(p) if (x ** 3 - 2) % p == 0]


assert roots(31) == [4, 7, 20] and roots(5) == [3] and roots(7) == []
# (x - 3)(x^2 + 3x + 4) = x^3 + 0x^2 + (4 - 9)x - 12
assert [(1) % 5, (3 - 3) % 5, (4 - 9) % 5, (-12) % 5] == [1, 0, 0, (-2) % 5]

ALT = ("Three panels. Each shows the roots alpha_1, alpha_2, alpha_3 of x cubed minus 2 in a row twice, with arrows "
       "from each root to its image under Frobenius. Modulo 31, where x cubed minus 2 is (x minus 4)(x minus 7)(x "
       "minus 20), the arrows go straight down: the identity, cycle type 1+1+1. Modulo 5, where it is (x minus 3)"
       "(x squared plus 3x plus 4), alpha_1 goes to itself and alpha_2 and alpha_3 swap: a transposition, cycle "
       "type 1+2. Modulo 7, where it is irreducible, alpha_1 goes to alpha_2, alpha_2 to alpha_3 and alpha_3 to "
       "alpha_1: a 3-cycle, cycle type 3.")

PANELS = [
    (31, r"(x-4)(x-7)(x-20)", {0: 0, 1: 1, 2: 2}, "identity, 1+1+1"),
    (5, r"(x-3)(x^2+3x+4)", {0: 0, 1: 2, 2: 1}, "a transposition, 1+2"),
    (7, r"\text{irreducible}", {0: 1, 1: 2, 2: 0}, "a 3-cycle, 3"),
]
DX, TOP, BOT = 0.55, 1.0, 0.0


@figure("a5-cgal-frobenius", size=(5.3, 1.9), alt=ALT)
def frob(c):
    for j, (p, fac, perm, words) in enumerate(PANELS):
        x0 = (j - 1) * 2.0
        c.label((x0, TOP + 0.75), rf"p={p}", pos="center", size="footnotesize")
        c.label((x0, TOP + 0.42), fac, pos="center", size="scriptsize", color="muted")
        for i in range(3):
            c.label((x0 + (i - 1) * DX, TOP), rf"\alpha_{i + 1}", pos="center", size="footnotesize")
            c.label((x0 + (i - 1) * DX, BOT), rf"\alpha_{i + 1}", pos="center", size="footnotesize")
        for i, k in perm.items():
            col = "muted" if i == k else "accent"
            c.arrow((x0 + (i - 1) * DX, TOP - 0.16), (x0 + (k - 1) * DX, BOT + 0.17), color=col, width=0.6)
        c.text((x0, BOT - 0.4), words, size="scriptsize", color="muted")
