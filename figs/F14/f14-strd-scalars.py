"""F14, Chapter 3, fig:strd-scalars. Two scalars commute: the box s goes around t on the left side.

The program checks that s falls and t rises from picture to picture, and that s is never on the right of t.
"""

from mhb.figlib import FULL, figure

from _strings14 import box, frame

PLACES = [((0.75, 1.75), (0.75, 0.65)), ((0.4, 1.5), (1.1, 0.9)), ((0.4, 1.2), (1.1, 1.2)), ((0.4, 0.9), (1.1, 1.5)),
          ((0.75, 0.65), (0.75, 1.75))]                # the places of s and of t
for (s, t), (s1, t1) in zip(PLACES, PLACES[1:]):
    assert s1[1] < s[1] and t1[1] > t[1] and s[0] <= t[0] and s1[0] <= t1[0]

ALT = ("Five pictures in a row with equality signs between them. In the first one the box s is above the box t. Then s is "
       "on the left of t, first higher than t, then at the same height, then lower. In the last one t is above s.")


@figure("f14-strd-scalars", size=(FULL, 1.75), alt=ALT)
def scalars(a):
    wide, high, step = 1.5, 2.4, 2.15
    for k, (s, t) in enumerate(PLACES):
        x = k * step
        frame(a, x, 0.0, x + wide, high)
        box(a, (x + s[0], s[1]), "s")
        box(a, (x + t[0], t[1]), "t")
        if k:
            a.label((x - (step - wide) / 2, high / 2), "=", pos="center", size="small")
    for k, tex in ((0, r"t \circ s"), (2, r"s \otimes t"), (4, r"s \circ t")):
        a.label((k * step + wide / 2, -0.35), tex, pos="center", size="small")
