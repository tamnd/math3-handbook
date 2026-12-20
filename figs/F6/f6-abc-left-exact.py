"""F6, Chapter 9, fig:abc-left-exact. The functor Hom(Z/2, -) keeps the exactness of 0 → Z → Z → Z/2 → 0 at the left end, but not at the right end.

(a) The short exact sequence 0 → Z → Z → Z/2 → 0, with the maps 2 and the reduction mod 2. (b) Its image under
Hom(Z/2, -) is 0 → 0 → 0 → Z/2 → 0, since a map Z/2 → A is an element a of A with 2a = 0. The sequence
0 → 0 → 0 → Z/2 is exact, but the map 0 → Z/2 is not onto. The program finds the elements a with 2a = 0 in Z, among
the integers from -50 to 50, and in Z/2, and checks that the image of the last map has 1 of the 2 elements.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram

box = range(-50, 51)
assert all(2 * x != 2 * y for x in box for y in box if x != y)                 # 2 is one to one
assert {2 * x for x in box} >= {y for y in range(-50, 51) if y % 2 == 0}         # im 2 = ker(mod 2) on the box
assert {y % 2 for y in box} == {0, 1}                                          # mod 2 is onto
hom_Z = [a for a in box if 2 * a == 0]               # Hom(Z/2, Z): the a in Z with 2a = 0
hom_Z2 = [a for a in range(2) if 2 * a % 2 == 0]     # Hom(Z/2, Z/2)
assert hom_Z == [0] and hom_Z2 == [0, 1]
image = {a % 2 for a in hom_Z}                       # Hom(Z/2, mod 2) sends a to a mod 2
assert len(image) == 1 and len(hom_Z2) == 2          # 1 of the 2 elements: not onto

ALT = ("Left: the row 0, Z, Z, Z/2, 0 with the arrows 2 and mod 2. Right: the row 0, 0, 0, Z/2, 0 obtained by "
       "applying Hom(Z/2, -), with the arrow from 0 to Z/2 marked not onto, and the two hom groups named below.")


def row(c, objs, names, mark=None):
    d = Diagram(c, size="small", label_size="scriptsize")
    xs = (0.0, 0.9, 1.9, 2.9, 3.8)
    for k, (x, t) in enumerate(zip(xs, objs)):
        d.obj(str(k), (x, 0.6), t)
    for k, n in enumerate(names):
        d.arr(str(k), str(k + 1), n, color="accent" if k == mark else "ink")
    return d


@figure("f6-abc-left-exact", size=(FULL, 1.5), panels=2, alt=ALT)
def left_exact(a, b):
    row(a, ("0", r"\mathbb{Z}", r"\mathbb{Z}", r"\mathbb{Z}/2", "0"), ("", "2", r"\mathrm{mod}\ 2", ""))
    a.caption = "a short exact sequence"
    row(b, ("0", "0", "0", r"\mathbb{Z}/2", "0"), ("", "", r"\text{not onto}", ""), mark=2)
    b.label((1.9, 0.05), r"\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) = 0", size="scriptsize", pos="center")
    b.label((1.9, -0.35), r"\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2", size="scriptsize",
            pos="center")
    b.caption = r"after $\operatorname{Hom}(\mathbb{Z}/2, -)$"
