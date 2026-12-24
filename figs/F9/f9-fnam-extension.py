"""F9, Chapter 5, fig:fnam-extension. The model M inside M[G], with the same ordinals."""

from mhb.figlib import FULL, figure, tint

TOP = 3.0
INNER, OUTER = 0.42, 0.85                 # half width over height for M and for M[G]
NEW = (1.05, 1.9)                         # the place of G
OLD = (-0.35, 1.7)                        # the place of the poset
assert INNER * NEW[1] < NEW[0] < OUTER * NEW[1] and abs(OLD[0]) < INNER * OLD[1]

ALT = ("Two cones with the same tip at the bottom and the same height alpha. The narrow cone in the middle is M, and "
       "the wide cone around it is M[G]. The part between the two is coloured. The ordinals are a vertical line in the "
       "middle. The poset P is a point in M, and G is a point in the coloured part.")


@figure("f9-fnam-extension", size=(FULL * 0.62, 2.2), alt=ALT)
def extension(c):
    for w, col, fill in ((OUTER, "accent", tint("accent", 0.82)), (INNER, "ink", "white")):
        c.polygon([(0, 0), (w * TOP, TOP), (-w * TOP, TOP)], color=col, width=0.9, fill=fill)
    c.segment((0, 0), (0, TOP), color="muted", width=0.8, dash="dashed")
    c.label((0, TOP), r"\alpha", pos="above", size="footnotesize", gap=4)
    c.label((-0.62, 2.6), "M", pos="center", size="footnotesize")
    c.label((-1.75, 2.6), "M[G]", pos="center", size="footnotesize", color="accent")
    c.point(OLD, r=2.0, color="ink")
    c.label(OLD, r"\mathbb{P}", pos="below", size="footnotesize", gap=4)
    c.point(NEW, r=2.2, color="accent")
    c.label(NEW, "G", pos="above", size="footnotesize", color="accent", gap=4)
    c.arrow((1.7, 0.7), (0.06, 0.95), color="muted", width=0.6)
    c.text((2.35, 0.65), "ordinals", size="scriptsize")
