"""A6, Chapter 5, fig:tnsm-not-left-exact. Multiplication by 2 on Z, and its tensor product with Z/2, which is zero.

Left: the map Z -> Z, k -> 2k, on k = -2, ..., 2. Each k is drawn level with its image 2k, so the arrows are
horizontal; the odd numbers of the target are hollow, since they are not hit. The map is one to one. Right: the map
2 (x) id from Z (x) Z/2 to Z (x) Z/2. By prop:tnsm-unit both groups are Z/2 = {0, 1 (x) 1}, and the map sends 1 (x) 1 to
2 (x) 1 = 1 (x) 2 = 0. So it is the zero map, and it is not one to one. The program checks both maps on these
elements, with Z (x) Z/2 modelled as Z/2 by k (x) b -> kb mod 2.
"""

from mhb.figlib import FULL, figure

KS = range(-2, 3)
TARGET = range(-4, 5)
image = {k: 2 * k for k in KS}
assert len(set(image.values())) == len(KS)                        # one to one
assert [j for j in TARGET if j not in image.values()] == [-3, -1, 1, 3]


def model(k, b):                                                  # k (x) b in Z (x) Z/2 is kb mod 2
    return (k * b) % 2


def times2_tensor_id(x):                                          # (2 (x) id)(k (x) b) = 2k (x) b
    return model(2 * x, 1)


assert model(1, 1) == 1 and times2_tensor_id(1) == 0 and times2_tensor_id(0) == 0
assert model(2, 1) == model(1, 2 % 2) == 0                        # 2 (x) 1 = 1 (x) 2 = 1 (x) 0

ALT = ("Two panels. Left: two columns of dots, the integers minus 2 to 2 on the left and minus 4 to 4 on the right. "
       "Horizontal arrows join k to 2k. The odd integers on the right are hollow, as no arrow reaches them. The "
       "arrows are labelled times 2, and the map is one to one. Right: two columns with the two elements 0 and 1 "
       "tensor 1 of Z tensor Z mod 2. The arrow from 0 goes to 0, and the arrow from 1 tensor 1, in the accent "
       "colour, also goes down to 0, since 2 tensor 1 equals 1 tensor 2, which is 0. The 1 tensor 1 on the right is "
       "hollow. The map 2 tensor id is zero.")

H = 0.32


@figure("a6-tnsm-not-left-exact", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.0), alt=ALT)
def not_left_exact(a, b):
    for j in TARGET:
        hit = j in image.values()
        a.point((2.4, j * H), color="ink" if hit else "muted", hollow=not hit, r=2.0)
        a.label((2.55, j * H), str(j), pos="right", size="scriptsize", color="ink" if hit else "muted")
    for k in KS:
        a.point((0.0, 2 * k * H), r=2.0)
        a.label((-0.15, 2 * k * H), str(k), pos="left", size="scriptsize")
        a.arrow((0.15, 2 * k * H), (2.25, 2 * k * H), width=0.6)
    a.label((1.2, 5 * H), r"k \mapsto 2k", pos="center", size="footnotesize")
    a.label((0.0, -5.6 * H), r"\mathbb{Z}", pos="center", size="footnotesize")
    a.label((2.4, -5.6 * H), r"\mathbb{Z}", pos="center", size="footnotesize")

    y1, y0 = 2.0 * H, -2.0 * H
    for x, side in ((0.0, "left"), (2.4, "right")):
        b.point((x, y0), r=2.0)
        b.label((x + (-0.15 if side == "left" else 0.15), y0), "0", pos=side, size="scriptsize")
    b.point((0.0, y1), color="accent", r=2.0)
    b.label((-0.15, y1), r"1 \otimes 1", pos="left", size="scriptsize", color="accent")
    b.point((2.4, y1), color="muted", hollow=True, r=2.0)
    b.label((2.55, y1), r"1 \otimes 1", pos="right", size="scriptsize", color="muted")
    b.arrow((0.15, y0), (2.25, y0), width=0.6)
    b.arrow((0.15, y1 - 0.05), (2.25, y0 + 0.07), color="accent", width=0.8)
    b.label((1.2, 5 * H), r"2 \otimes \mathrm{id}", pos="center", size="footnotesize")
    b.label((1.2, y0 - 1.3 * H), r"1 \otimes 1 \mapsto 2 \otimes 1 = 1 \otimes 2 = 0", pos="center", size="scriptsize",
            color="accent")
    b.label((0.0, -5.6 * H), r"\mathbb{Z} \otimes \mathbb{Z}/2", pos="center", size="footnotesize")
    b.label((2.4, -5.6 * H), r"\mathbb{Z} \otimes \mathbb{Z}/2", pos="center", size="footnotesize")
