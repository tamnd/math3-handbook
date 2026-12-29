"""F10, Chapter 4, fig:gira-functors. The two functors of the proof, and the site of Z/2-sets on two generators.

A Z/2-set is a finite set with an involution sigma. The program lists all maps of Z/2-sets, the functions f with
f(sigma x) = sigma f(x), between the one-point set 1 and the group Z/2 acting on itself. It checks that there are
two maps Z/2 -> Z/2 (the identity and sigma), one map Z/2 -> 1, one map 1 -> 1 and no map 1 -> Z/2.
"""

import math
from itertools import product

from mhb.figlib import FULL, figure, tint

ONE = ([0], {0: 0})
Z2 = ([0, 1], {0: 1, 1: 0})


def maps(X, Y):
    out = []
    for vals in product(Y[0], repeat=len(X[0])):
        f = dict(zip(X[0], vals))
        if all(f[X[1][x]] == Y[1][f[x]] for x in X[0]):
            out.append(f)
    return out


COUNT = {("Z2", "Z2"): len(maps(Z2, Z2)), ("Z2", "1"): len(maps(Z2, ONE)), ("1", "1"): len(maps(ONE, ONE)),
         ("1", "Z2"): len(maps(ONE, Z2))}
assert COUNT == {("Z2", "Z2"): 2, ("Z2", "1"): 1, ("1", "1"): 1, ("1", "Z2"): 0}
assert {tuple(f.values()) for f in maps(Z2, Z2)} == {(0, 1), (1, 0)}

ALT = ("Two panels. In the first, a large rounded box E holds a small box C G. To its right is a box for the sheaves "
       "on C G with the topology J G. An upper arrow phi goes from E to the sheaves, and a lower arrow L goes back. "
       "In the second, two dots Z 2 and 1, with an arrow pi from Z 2 to 1, and two loops at Z 2 marked 1 and "
       "sigma.")


@figure("f10-gira-functors", size=(FULL * 0.95, 1.9), panels=2, share=False, ratios=(1.7, 1.0), alt=ALT)
def functors(a, b):
    a.rounded_rect(0.0, 0.0, 2.0, 2.0, 0.25, color="ink", width=0.8)
    a.rounded_rect(0.35, 0.3, 1.25, 0.95, 0.15, color="accent", width=0.8, fill=tint("accent", 0.85))
    a.label((1.0, 1.5), "\\mathcal{E}", pos="center")
    a.label((0.8, 0.62), "\\mathcal{C}_{\\mathcal{G}}", pos="center", size="footnotesize")
    a.rounded_rect(4.0, 0.3, 6.2, 1.7, 0.25, color="ink", width=0.8)
    a.label((5.1, 1.0), "\\mathsf{Sh}(\\mathcal{C}_{\\mathcal{G}}, J_{\\mathcal{G}})", pos="center",
            size="footnotesize")
    a.arrow((2.15, 1.35), (3.85, 1.35), label="\\Phi", pos="above", at=0.5)
    a.arrow((3.85, 0.65), (2.15, 0.65), label="L", pos="below", at=0.5)
    a.caption = "$\\Phi$ and its left adjoint $L$"
    z, one = (0.0, 0.0), (2.0, 0.0)
    b.view(-1.0, 2.4, -1.0, 1.0)
    b.point(z, label="\\mathbb{Z}/2", pos="below right", gap=4)
    b.point(one, label="1", pos="below", gap=5)
    b.arrow((0.15, 0.0), (1.85, 0.0), label="\\pi", pos="above", at=0.5, color="accent")
    for ang, tex in ((125, "1"), (235, "\\sigma")):
        u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        b.arc((0.36 * u[0], 0.36 * u[1]), 0.24, ang + 180 + 40, ang + 180 - 40, color="accent", arrow="->")
        b.label((0.78 * u[0], 0.78 * u[1]), tex, pos="center", size="footnotesize", color="accent")
    b.caption = f"{COUNT[('Z2', 'Z2')]} maps $\\mathbb{{Z}}/2 \\to \\mathbb{{Z}}/2$, {COUNT[('1', 'Z2')]} maps $1 \\to \\mathbb{{Z}}/2$"
