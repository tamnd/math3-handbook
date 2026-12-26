"""F14, Chapter 3, fig:strd-interchange. Two boxes side by side in the two orders, and at the same height.

The first two pictures are layered diagrams. The program checks that the layers fit and that both have the same source
and the same target.
"""

from mhb.figlib import FULL, figure

from _strings14 import box, layered, strand, words

F = ("f", ("A",), ("A'",))
G = ("g", ("B",), ("B'",))
ORDERS = [[(0, *F), (1, *G)], [(1, *G), (0, *F)]]
for order in ORDERS:
    ws = words(("A", "B"), order)
    assert ws[0] == ("A", "B") and ws[-1] == ("A'", "B'")

ALT = ("Three pictures with the strands A and B at the top and A' and B' at the bottom, and equality signs between them. "
       "The box f is on the strand on the left and the box g is on the strand on the right. In the first picture f is "
       "higher than g, in the second g is higher than f, and in the third both have the same height.")


@figure("f14-strd-interchange", size=(FULL, 2.1), alt=ALT)
def interchange(a):
    step, top = 3.6, 2.4
    names = (r"(1 \otimes g) \circ (f \otimes 1)", r"(f \otimes 1) \circ (1 \otimes g)", r"f \otimes g")
    for k, name in enumerate(names):
        x = k * step
        if k < 2:
            layered(a, ("A", "B"), ORDERS[k], [(x, x + 1.1)] * 3, (top, top / 2, 0.0))
        else:
            for s in (x, x + 1.1):
                strand(a, [(s, top), (s, 0.0)])
            box(a, (x, top / 2), "f")
            box(a, (x + 1.1, top / 2), "g")
        for s, u, v in ((x, "A", "A'"), (x + 1.1, "B", "B'")):
            a.label((s, top), u, pos="above", size="small")
            a.label((s, 0.0), v, pos="below", size="small")
        a.label((x + 0.55, -0.85), name, pos="center", size="small")
        if k:
            a.label((x - (step - 1.1) / 2, top / 2), "=", pos="center", size="small")
