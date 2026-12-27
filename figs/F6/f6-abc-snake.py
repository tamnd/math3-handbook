"""F6, Chapter 9, fig:abc-snake. The snake lemma: a map of exact rows gives a six-term exact sequence through the kernels and the cokernels of the vertical maps.

(a) Rows A → B → C → 0 and 0 → A' → B' → C' with vertical maps a, b, c. The connecting map δ: ker c → coker a lifts z
to y in B, sends y by b into the image of A', and takes the class of the preimage in coker a. (b) Both rows are
0 → Z/2 → Z/4 → Z/2 → 0, and the vertical maps are 0, 2 and 0. Each of the six groups has 2 elements, and δ is an
isomorphism. The program checks that the squares commute and the rows are exact, checks that δ does not depend on
the lift, and checks exactness at the four inner places of the sequence.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram

A, B, C = 2, 4, 2                                   # the groups Z/2, Z/4, Z/2 of each row
i = lambda x: 2 * x % B                             # Z/2 → Z/4
p = lambda y: y % C                                 # Z/4 → Z/2
va = lambda x: 0                                    # the vertical maps 0, 2, 0
vb = lambda y: 2 * y % B
vc = lambda z: 0
assert all(vb(i(x)) == i(va(x)) for x in range(A)) and all(vc(p(y)) == p(vb(y)) for y in range(B))
assert len({i(x) for x in range(A)}) == A and {i(x) for x in range(A)} == {y for y in range(B) if p(y) == 0}
assert {p(y) for y in range(B)} == set(range(C))
kerA = {x for x in range(A) if va(x) == 0}
kerB = {y for y in range(B) if vb(y) == 0}
kerC = {z for z in range(C) if vc(z) == 0}
imA, imB, imC = {va(x) for x in range(A)}, {vb(y) for y in range(B)}, {vc(z) for z in range(C)}
cls = lambda x, H, n: min((x + h) % n for h in H)   # the least element of a coset
cokA = {cls(x, imA, A) for x in range(A)}
cokB = {cls(y, imB, B) for y in range(B)}
cokC = {cls(z, imC, C) for z in range(C)}
assert [len(s) for s in (kerA, kerB, kerC, cokA, cokB, cokC)] == [2] * 6


def delta(z):
    vals = set()
    for y in range(B):
        if p(y) == z:                                 # a lift of z
            x = [x for x in range(A) if i(x) == vb(y)]
            assert len(x) == 1                        # b(y) is in the image of A', with one preimage
            vals.add(cls(x[0], imA, A))
    assert len(vals) == 1                             # δ(z) does not depend on the lift
    return vals.pop()


d = {z: delta(z) for z in kerC}
assert sorted(d.values()) == sorted(cokA)             # δ is onto, so bijective: an isomorphism
assert {i(x) for x in kerA} == {y for y in kerB if p(y) == 0}                        # exact at ker b
assert {p(y) for y in kerB} == {z for z in kerC if d[z] == cls(0, imA, A)}           # exact at ker c
assert set(d.values()) == {cls(x, imA, A) for x in range(A) if i(x) in imB}          # exact at coker a
assert {cls(i(x), imB, B) for x in range(A)} == {cls(y, imB, B) for y in range(B) if p(y) in imC}  # at coker b

ALT = ("Left: a grid with the kernels of a, b, c on top, the rows A, B, C, 0 and 0, A', B', C' in the middle, and "
       "the cokernels of a, b, c at the bottom, with a long arrow delta that bends in straight pieces from ker c "
       "around the right side and the bottom to coker a. Right: the same grid for the rows 0, Z/2, Z/4, Z/2, 0 and "
       "the vertical maps 0, 2, 0, with every kernel and cokernel a group of order 2 and delta an isomorphism.")


def grid(c, names, verts, dtex):
    d = Diagram(c, size="footnotesize", label_size="scriptsize")
    ys = (2.7, 1.8, 0.9, 0.0)
    for r, y in enumerate(ys):
        for k, x in enumerate((1.0, 2.6, 4.2)):
            d.obj(f"{r}{k}", (x, y), names[r][k])
    d.obj("0R", (5.3, 1.8), "0")
    d.obj("0L", (0.0, 0.9), "0")
    for r in range(4):
        for k in range(2):
            d.arr(f"{r}{k}", f"{r}{k + 1}")
    d.arr("12", "0R")
    d.arr("0L", "20")
    for k in range(3):
        d.arr(f"0{k}", f"1{k}")
        d.arr(f"1{k}", f"2{k}", verts[k], side="right")
        d.arr(f"2{k}", f"3{k}")
    pts = [(4.2 + 0.5, 2.7), (5.75, 2.7), (5.75, -0.55), (1.0, -0.55), (1.0, -0.22)]
    c.path(pts, color="accent", arrow="->", smooth=False)
    c.label((5.75, 1.1), dtex, pos="right", color="accent", size="scriptsize")


@figure("f6-abc-snake", size=(FULL, 2.6), panels=2, alt=ALT)
def snake(a, b):
    grid(a, ((r"\operatorname{ker} a", r"\operatorname{ker} b", r"\operatorname{ker} c"), ("A", "B", "C"), ("A'", "B'", "C'"),
             (r"\operatorname{coker} a", r"\operatorname{coker} b", r"\operatorname{coker} c")), "abc", r"\delta")
    a.caption = "the snake lemma"
    z2, z4 = r"\mathbb{Z}/2", r"\mathbb{Z}/4"
    grid(b, ((z2, r"\langle 2 \rangle", z2), (z2, z4, z2), (z2, z4, z2),
             (z2, r"\mathbb{Z}/4 / \langle 2 \rangle", z2)), ("0", "2", "0"), r"\delta \ (\cong)")
    b.caption = r"the rows $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$"
