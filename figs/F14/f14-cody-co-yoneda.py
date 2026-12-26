"""F14, Chapter 8, fig:cody-co-yoneda. The coend of C(x, 1) x F(x) for a category with one arrow f from 0 to 1.

The program computes the classes of the pairs and the one pair with the identity in each class.
"""

from mhb.figlib import FULL, figure, tint

from _f14 import Diagram

F = {"p": "s", "q": "s", "r": "t"}
CLASSES = {y: [("f", x) for x in F if F[x] == y] + [("1", y)] for y in "st"}
assert all(sum(h == "1" for h, _ in cl) == 1 for cl in CLASSES.values())
assert sum(map(len, CLASSES.values())) == 5

ALT = ("Two rows of pairs. The upper row, at the object 0, has the pairs (f, p), (f, q), (f, r). The lower row, at the "
       "object 1, has the pairs (1, s) and (1, t). Arrows go from (f, p) and from (f, q) to (1, s), and one arrow goes "
       "from (f, r) to (1, t). Two shaded boxes are the classes: the left one holds three pairs, the right one two.")
AT = {"p": 0.0, "q": 1.9, "r": 4.4, "s": 0.95, "t": 4.4}


@figure("f14-cody-co-yoneda", size=(FULL, 1.8), alt=ALT)
def co_yoneda(c):
    for x0, x1 in ((-0.65, 2.55), (3.6, 5.2)):
        c.rounded_rect(x0, -0.4, x1, 1.8, 0.2, color=None, fill=tint("accent"))
    d = Diagram(c)
    for cl in CLASSES.values():
        for h, x in cl:
            d.obj(x, (AT[x], 1.4 if h == "f" else 0.0), f"({h}, {x})", color="accent" if h == "1" else "ink")
    for x, y in F.items():
        d.arr(x, y, "f", side="right" if x == "p" else "left")
    c.text((-1.0, 1.4), "at the object 0", pos="left", size="footnotesize", color="muted")
    c.text((-1.0, 0.0), "at the object 1", pos="left", size="footnotesize", color="muted")
