"""F10, Chapter 2, fig:gtop-atomic. The square that joins two injections out of one set.

The injections i: {x} -> {x, y} and j: {x} -> {x, z} are joined by the inclusions i' and j' into {x, y, z}: the two
paths from {x} give the same map. This is the condition on squares for the category of finite sets and injections
with its arrows turned round, read in the category itself. The program checks that the four maps are injective and
that the square commutes.
"""

from mhb.figlib import figure

from _gtop import Diagram

C, D, E, B = ("x",), ("x", "y"), ("x", "z"), ("x", "y", "z")
i = {"x": "x"}
j = {"x": "x"}
i2 = {"x": "x", "y": "y"}
j2 = {"x": "x", "z": "z"}
for f, src, dst in ((i, C, D), (j, C, E), (i2, D, B), (j2, E, B)):
    assert sorted(f) == sorted(src) and set(f.values()) <= set(dst)
    assert len(set(f.values())) == len(f)  # injective
assert {a: i2[i[a]] for a in C} == {a: j2[j[a]] for a in C}
assert set(i2.values()) | set(j2.values()) == set(B) and set(i2.values()) & set(j2.values()) == {"x"}

ALT = ("A commutative square drawn as a diamond. On the left the set {x}; at the top {x, y}; at the bottom {x, z}; "
       "on the right {x, y, z}. Arrows i and j go from {x} to the top and bottom sets, and arrows i prime and j prime "
       "go from them to {x, y, z}.")


def tex(s):
    return r"\{" + ", ".join(s) + r"\}"


@figure("f10-gtop-atomic", size=(3.4, 1.5), alt=ALT)
def atomic(c):
    d = Diagram(c, size="footnotesize", label_size="footnotesize")
    d.obj("c", (0.0, 0.0), tex(C))
    d.obj("d", (1.5, 0.65), tex(D))
    d.obj("e", (1.5, -0.65), tex(E))
    d.obj("b", (3.0, 0.0), tex(B))
    d.arr("c", "d", "i", side="left")
    d.arr("c", "e", "j", side="right")
    d.arr("d", "b", "i'", side="left")
    d.arr("e", "b", "j'", side="right")
