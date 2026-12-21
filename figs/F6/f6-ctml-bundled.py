"""F6, Chapter 13, fig:ctml-bundled. An object and a morphism of GrpCat.

(a) The object GrpCat.of (Multiplicative (ZMod 4)): a box that holds the carrier, the four residues modulo 4, and the
instance of Group on it. (b) The morphism to GrpCat.of (Multiplicative (ZMod 2)): a box that holds the homomorphism
that reduces modulo 2. The program checks that the reduction respects the operation on all 16 pairs.
"""

from mhb.figlib import FULL, figure

G, H = range(4), range(2)
red = {x: x % 2 for x in G}
pairs = [(x, y) for x in G for y in G]
assert len(pairs) == 16 and all(red[(x + y) % 4] == (red[x] + red[y]) % 2 for x, y in pairs)
assert [red[x] for x in G] == [0, 1, 0, 1]

ALT = ("Left: a rounded box labelled GrpCat.of, holding a row of four dots 0, 1, 2, 3 and the words carrier and "
       "Group instance. Right: four dots above two dots, with arrows from 0, 1, 2, 3 "
       "to 0, 1, 0, 1, inside a dashed box labelled f.hom.")


def group_box(c, x0, n, name):
    c.rounded_rect(x0 - 0.3, -0.55, x0 + 0.6 * (n - 1) + 0.3, 0.45, 0.12, color="muted")
    for i in range(n):
        c.point((x0 + 0.6 * i, 0.0), color="series1")
        c.label((x0 + 0.6 * i, 0.0), str(i), pos="above", size="scriptsize")
    c.text((x0 + 0.3 * (n - 1), -0.35), name, size="scriptsize", color="muted")


@figure("f6-ctml-bundled", size=(FULL, 1.6), panels=2, alt=ALT)
def bundled(a, b):
    group_box(a, 0.0, 4, r"carrier and \texttt{Group} instance")
    a.text((0.9, 0.7), r"\texttt{GrpCat.of (Multiplicative (ZMod 4))}", size="scriptsize")
    a.caption = "an object: a type and an instance"
    for i in G:
        b.point((0.6 * i, 0.8), color="series1")
        b.label((0.6 * i, 0.8), str(i), pos="above", size="scriptsize")
    for j in H:
        b.point((0.3 + 1.2 * j, -0.6), color="series2")
        b.label((0.3 + 1.2 * j, -0.6), str(j), pos="below", size="scriptsize")
    for i in G:
        b.arrow((0.6 * i, 0.7), (0.3 + 1.2 * red[i], -0.5), color="muted")
    b.rounded_rect(-0.35, -1.0, 2.15, 1.2, 0.12, color="muted", dash="dashed")
    b.text((2.3, 0.1), r"\texttt{f.hom}", pos="right", size="scriptsize")
    b.caption = r"a morphism: a homomorphism $x \mapsto x \bmod 2$"
