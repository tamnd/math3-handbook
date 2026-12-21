"""A6, Chapter 9, fig:flen-ks-fails. Two decompositions of R^2 for R = Z[sqrt(-5)].

Left: two boxes R and R. Right: two boxes I and J, in the accent colour, with I = (2, 1 + sqrt(-5)) and
J = (3, 1 + sqrt(-5)). The middle holds the isomorphisms I + J = R + IJ and IJ = (1 + sqrt(-5)) = R. Below: I is not
isomorphic to R. The program checks the norms N(2) = 4, N(3) = 9, N(1 + sqrt(-5)) = 6, and that 6 is the gcd of the
norms of the products of the generators of I and J, consistent with IJ = (1 + sqrt(-5)).
"""

from math import gcd

from mhb.figlib import FULL, figure


def norm(z):
    a, b = z
    return a * a + 5 * b * b


def mul(z, w):
    return (z[0] * w[0] - 5 * z[1] * w[1], z[0] * w[1] + z[1] * w[0])


I_GEN = [(2, 0), (1, 1)]
J_GEN = [(3, 0), (1, 1)]
assert [norm(z) for z in I_GEN + J_GEN] == [4, 6, 9, 6]
G = 0
for z in I_GEN:
    for w in J_GEN:
        G = gcd(G, norm(mul(z, w)))
assert G == 6 == norm((1, 1))

ALT = ("Left: two boxes R and R side by side, the module R plus R. Right: two boxes I and J in the accent colour, "
       "the module I plus J, with I the ideal of 2 and 1 plus root minus 5 and J the ideal of 3 and 1 plus root "
       "minus 5. Between them: I plus J is isomorphic to R plus I J, and I J is the principal ideal of 1 plus "
       "root minus 5, isomorphic to R. Below: I is not isomorphic to R.")

W, H = 1.0, 0.55
GAP = 0.22                 # room between the two boxes for the plus sign


@figure("a6-flen-ks-fails", size=(FULL, 1.9), alt=ALT)
def ks_fails(c):
    for x0, names, color in ((0.0, ["R", "R"], "ink"), (5.0, ["I", "J"], "accent")):
        for k, t in enumerate(names):
            x = x0 + k * (W + GAP)
            c.rounded_rect(x, 0, x + W, H, 0.08, color=color, width=0.8)
            c.label((x + W / 2, H / 2), t, pos="center", size="footnotesize", color=color)
        c.label((x0 + W + GAP / 2, H / 2), r"\oplus", pos="center", size="footnotesize")
    c.label((3.6, 0.55), r"I \oplus J \cong R \oplus IJ", pos="center", size="footnotesize")
    c.label((3.6, 0.05), r"IJ = (1 + \sqrt{-5}) \cong R", pos="center", size="footnotesize")
    c.label((5.0 + W + GAP / 2, -0.35), r"I = (2, 1 + \sqrt{-5}), \ J = (3, 1 + \sqrt{-5})", pos="center",
            size="footnotesize", color="accent")
    c.label((3.6, -0.4), r"I \not\cong R", pos="center", size="footnotesize")
