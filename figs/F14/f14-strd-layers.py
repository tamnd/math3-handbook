"""F14, Chapter 3, fig:strd-layers. A diagram with three boxes, cut into its layers.

The words on the borders are computed from the layers.
"""

from mhb.figlib import figure, style

from _strings14 import layered, words

LAYERS = [(0, "f", ("a", "b"), ("c",)), (1, "g", ("c",), ("b", "a")), (2, "k", ("a",), ())]
WORDS = words(("a", "b", "c"), LAYERS)
assert ["".join(w) for w in WORDS] == ["abc", "cc", "cba", "cb"]
NAMES = (r"\bigl((), f, c\bigr)", r"\bigl(c, g, ()\bigr)", r"\bigl(c\,b, k, ()\bigr)")

ALT = ("Three strips below each other, cut by four dashed lines. In the first strip the box f joins the strands a and b "
       "to a strand c, and a strand c runs on the right. In the second strip the box g on the right splits this strand "
       "into b and a. In the third strip the box k ends the strand a. The words on the lines are a b c, then c c, then "
       "c b a, then c b. The layers are ((), f, c), (c, g, ()) and (c b, k, ()).")


@figure("f14-strd-layers", size=(4.7, 3.1), alt=ALT)
def layers(a):
    xs = [(0.0, 1.0, 2.5), (0.5, 2.5), (0.5, 2.0, 3.0), (0.5, 2.0)]
    ys = (3.9, 2.6, 1.3, 0.0)
    for y in ys:
        a.path([(-0.5, y), (3.6, y)], color="muted", width=style.CTRL, dash="dashed")
    layered(a, WORDS[0], LAYERS, xs, ys, tails=0.35)
    for y, w in zip(ys, WORDS):
        a.label((4.4, y), r"\,".join(w), pos="center", size="small")
    for r, name in enumerate(NAMES):
        a.label((6.2, (ys[r] + ys[r + 1]) / 2), name, pos="center", size="small")
    a.text((4.4, 4.6), "word", size="footnotesize", color="muted")
    a.text((6.2, 4.6), "layer", size="footnotesize", color="muted")
    for x, s in zip(xs[0], WORDS[0]):
        a.label((x, ys[0] + 0.35), s, pos="above", size="small")
    for x, s in zip(xs[-1], WORDS[-1]):
        a.label((x, ys[-1] - 0.35), s, pos="below", size="small")
