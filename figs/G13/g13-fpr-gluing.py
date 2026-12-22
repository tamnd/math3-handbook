"""G13, Chapter 4, fig:fpr-gluing. The two gluings in the construction of the fibre product over an affine base."""

from mhb.figlib import FULL, figure, tint

W, H = 1.62, 1.35
D = 0.2

ALT = ("Three pictures. Left, four separate rectangles in two rows and two columns, one for each product of X_i and Y_j. Middle, "
       "two horizontal strips, one for each Y_j, with a dashed line in each strip where the two pieces overlap. Right, one large "
       "rectangle, the product of X and Y over S.")


def box(c, x0, y0, x1, y1, k=0.88):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=0.8, closed=True, fill=tint("accent", k), layer=0)


@figure("g13-fpr-gluing", size=(FULL, 2.0), panels=3, alt=ALT)
def gluing(a, b, c):
    for w in (a, b, c):                      # the same frame for the three pictures
        w.path([(-W - D, -H - D), (W + D, H + D)], color=None)
    for i, x in ((1, -W - D), (2, D)):
        for j, y in ((1, -H - D), (2, D)):
            box(a, x, y, x + W, y + H)
            a.label((x + W / 2, y + H / 2), rf"X_{i} \times_S Y_{j}", pos="center", size="footnotesize")
    for j, y in ((1, -H - D), (2, D)):
        box(b, -W, y, W, y + H, 0.8)
        for s in (-0.18, 0.18):
            b.segment((s, y), (s, y + 0.33 * H), color="muted", width=0.6, dash="dashed")
            b.segment((s, y + 0.67 * H), (s, y + H), color="muted", width=0.6, dash="dashed")
        b.label((0, y + H / 2), rf"X \times_S Y_{j}", pos="center", size="footnotesize")
    box(c, -W, -H, W, H, 0.72)
    c.label((0, 0), r"X \times_S Y", pos="center", size="footnotesize")
