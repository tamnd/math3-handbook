"""A9, Chapter 4, fig:kill-derivations. ad L inside Der L, and its orthogonal space, which the proof shows is 0.

A diagram with no numbers: the two ideals of the proof that every derivation of a semisimple algebra is inner.
"""

from mhb.figlib import FULL, figure, tint

ALT = ("A large box named Der L holds two boxes side by side. The left one, shaded, is named ad L and is isomorphic to L. "
       "The right one, with a dashed border, is named (ad L) perp and holds a point delta. Between them stands the plus "
       "sign of a direct sum. An arrow leads from the right box to the text: ad(delta x) = [delta, ad x] = 0, so delta = 0.")


@figure("a9-kill-derivations", size=(FULL, 1.7), alt=ALT)
def derivations(c):
    c.rounded_rect(0, 0, 3.0, 1.35, 0.08, fill=tint("accent", 0.94), color="accent", width=0.6)
    c.label((0.1, 1.2), r"\operatorname{Der} L", pos="right", size="footnotesize")
    c.rounded_rect(0.12, 0.12, 1.55, 1.02, 0.06, fill=tint("accent", 0.72), color="accent", width=0.8)
    c.label((0.835, 0.57), r"\operatorname{ad} L \cong L", pos="center", size="footnotesize")
    c.label((1.71, 0.57), r"\oplus", pos="center", size="footnotesize")
    c.rounded_rect(1.87, 0.12, 2.88, 1.02, 0.06, color="ink", width=0.8, dash="dashed")
    c.label((2.375, 0.8), r"(\operatorname{ad} L)^{\perp}", pos="center", size="footnotesize")
    c.point((2.3, 0.4), color="ink")
    c.label((2.3, 0.4), r"\delta", pos="left", size="footnotesize", gap=4)
    c.arrow((2.38, 0.4), (3.25, 0.4), color="ink", width=0.7)
    c.label((3.28, 0.5), r"\operatorname{ad}(\delta x) = [\delta, \operatorname{ad} x] = 0", pos="right",
            size="footnotesize")
    c.label((3.28, 0.25), r"\text{for all } x \text{, so } \delta = 0", pos="right", size="footnotesize")
