"""A2, Chapter 11, fig:tp-contraction. Contraction in pictures: a box is a tensor, a string is a slot, and a string
that joins two slots is a contraction.

(a) A map T in Hom(V, W) = V* (x) W: a box with a string V coming in at the bottom and a string W going out at the
top. (b) The composite S T: the W string of T runs into S, so the W slot of T is contracted with the W* slot of S.
(c) The trace of T in End(V): the out string is bent round into the in string, no free string is left, and the result
is a number. The program places the boxes and draws the strings as smooth curves.
"""

from mhb.figlib import FULL, figure, style, tint

ALT = ("Three string diagrams. First, a box T with a string labelled V entering from below and a string labelled W "
       "leaving at the top. Second, two boxes stacked, T below and S above: V enters T, a string W joins T to S, and U "
       "leaves S at the top. Third, a box T whose top string bends round to the right and comes back into its bottom, "
       "a closed loop labelled V, so no string is free; it is labelled tr T.")


def box(c, x, y, name):
    c.rounded_rect(x - 0.45, y - 0.3, x + 0.45, y + 0.3, 0.08, fill=tint("accent", 0.85), color="accent",
                   width=style.VECTOR)
    c.label((x, y), name, pos="center")


@figure("a2-tp-contraction", size=(FULL, 1.9), panels=3, alt=ALT)
def contraction(a, b, c):
    a.segment((0, -1.4), (0, -0.3), width=style.VECTOR)
    a.segment((0, 0.3), (0, 1.4), width=style.VECTOR)
    box(a, 0, 0, "T")
    a.label((0, -1.0), "V", pos="right")
    a.label((0, 1.0), "W", pos="right")
    a.caption = r"$T \in V^{*} \otimes W$"
    b.segment((0, -1.4), (0, -0.95), width=style.VECTOR)
    b.segment((0, -0.35), (0, 0.35), color="accent", width=style.CURVE)
    b.segment((0, 0.95), (0, 1.4), width=style.VECTOR)
    box(b, 0, -0.65, "T")
    box(b, 0, 0.65, "S")
    b.label((0, -1.2), "V", pos="right")
    b.label((0, 0), "W", pos="right", color="accent")
    b.label((0, 1.2), "U", pos="right")
    b.caption = r"$ST$: the $W$ slots joined"
    loop = [(0, 0.3), (0, 0.7), (0.15, 1.0), (0.5, 1.1), (0.85, 1.0), (1.0, 0.7), (1.0, 0), (1.0, -0.7),
            (0.85, -1.0), (0.5, -1.1), (0.15, -1.0), (0, -0.7), (0, -0.3)]
    c.path(loop, color="accent", width=style.CURVE, smooth=True)
    box(c, 0, 0, "T")
    c.label((1.0, 0), "V", pos="right", color="accent")
    c.label((-0.5, 0), r"\operatorname{tr} T =", pos="left")
    c.caption = "the trace: no free string"
