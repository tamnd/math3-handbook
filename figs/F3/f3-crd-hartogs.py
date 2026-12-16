"""F3, Chapter 6, fig:crd-hartogs. The Hartogs number of a set A.

Each well-order of a subset of A has an order type, an ordinal. These order types form a set by replacement, and
an initial segment of the ordinals. The least ordinal not in it is h(A), and h(A) does not inject into A. The program
draws three well-ordered subsets of a set A and their order types on the ordinal line, and checks that each order type
is below h(A).
"""

from mhb.figlib import FULL, figure, tint

SUBSETS = [(0.6, 1.6, 2, "W_1"), (1.2, 1.0, 3, "W_2"), (0.9, 0.45, 4, "W_3")]
LINE_Y, H = -0.9, 7.0


def ox(i):
    return 3.6 + 0.45 * i


assert all(ox(k) < 6.2 < H for _, _, k, _ in SUBSETS)

ALT = ("On the left, a rounded box for a set A with three well-ordered subsets W_1, W_2, W_3 drawn as short chains of "
       "2, 3 and 4 dots. Arrows go from each subset to its order type on an ordinal line below: the ordinals 2, 3 and 4. "
       "A brace under the line marks all the order types of well-ordered subsets of A, and to the right of the brace a "
       "ring in the accent colour marks h(A), the least ordinal that is not such an order type.")


@figure("f3-crd-hartogs", size=(FULL * 0.8, 2.6), alt=ALT)
def hartogs(c):
    c.rounded_rect(0, 0, 2.6, 2.2, 0.2, color="ink", width=0.6, fill=tint("accent", 0.94))
    c.label((0.15, 2.2), "A", pos="below right")
    for x, y, k, name in SUBSETS:
        pts = [(x + 0.28 * i, y) for i in range(k)]
        c.path(pts, color="muted", width=0.5)
        for p in pts:
            c.point(p, r=1.4)
        c.label(pts[-1], name, pos="right", size="footnotesize")
        c.arrow((pts[-1][0] + 0.55, y), (ox(k), LINE_Y + 0.12), color="muted", width=0.4)
    c.path([(3.3, LINE_Y), (7.6, LINE_Y)], width=0.5)
    for i in range(6):
        c.point((ox(i), LINE_Y), r=1.3)
        c.label((ox(i), LINE_Y), str(i), pos="below", size="scriptsize")
    c.label((6.2, LINE_Y), r"\cdots", pos="below", size="footnotesize")
    c.brace((6.5, LINE_Y - 0.45), (3.5, LINE_Y - 0.45), r"\text{order types of well-ordered subsets of } A",
            size="footnotesize")
    c.point((H, LINE_Y), color="accent", hollow=True, r=2.6)
    c.label((H, LINE_Y), "h(A)", pos="below", color="accent", size="small", gap=4)
