"""F8, Chapter 5, fig:acfm-closures. The field F_3(t), dcl(A), acl(A) and K for A = {t} in characteristic 3.

The program checks the two facts the picture rests on. The binomial coefficients C(3, 1) and C(3, 2) are 0 modulo 3, so
the map u -> u^3 is additive in characteristic 3, and x^3 - t = (x - t^(1/3))^3 has one root. The polynomial x^2 - t
has the derivative 2x, which is not 0 at a root since 2 and t are not 0, so it has two roots.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

P = 3
assert [comb(P, k) % P for k in range(P + 1)] == [1, 0, 0, 1]
assert 2 % P != 0

BOXES = [((0, 0, 10.0, 3.2), "K"), ((0.35, 0.3, 7.3, 2.9), r"\operatorname{acl}(A)"),
         ((0.7, 0.6, 4.7, 2.6), r"\operatorname{dcl}(A)"), ((1.05, 0.9, 2.7, 2.1), r"\mathbb{F}_3(t)")]
for (o, _), (i, _) in zip(BOXES, BOXES[1:]):
    assert o[0] < i[0] and i[2] < o[2] and o[1] < i[1] and i[3] < o[3]

ALT = ("Four nested boxes, from the inside: F_3(t), dcl(A), acl(A), K. The point t is in F_3(t). The cube root of t is in "
       "dcl(A) outside F_3(t). A square root of t is in acl(A) outside dcl(A). A transcendental s is in K outside "
       "acl(A).")


@figure("f8-acfm-closures", size=(FULL * 0.95, 2.2), alt=ALT)
def closures(c):
    for k, (box, name) in enumerate(BOXES):
        c.rounded_rect(*box, 0.25, color="ink" if k == 0 else "accent", width=0.8,
                       fill=tint("accent", 0.95 - 0.08 * k))
        c.label((box[2] - 0.15, box[3] - 0.25), name, pos="left", size="small")
    c.point((1.9, 1.3), "t", pos="right", r=2.6, color="accent")
    c.point((3.7, 1.3), r"t^{1/3}", pos="below", r=2.6, color="accent")
    c.point((6.0, 1.3), r"\sqrt{t}", pos="below", r=2.6, color="accent")
    c.point((8.65, 1.3), "s", pos="below", r=2.6, hollow=True)
