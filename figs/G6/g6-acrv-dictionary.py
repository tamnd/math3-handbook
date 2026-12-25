"""G6, Chapter 8, fig:acrv-dictionary. Surfaces and function fields, with the arrows in opposite directions.

(a) A map F of degree n from X to Y and the homomorphism F^* from M(Y) to M(X). (b) A function f of degree n on X, a
map to P^1, and the inclusion of C(f) in M(X). The picture is a diagram: it states no numbers.
"""

from mhb.figlib import FULL, figure

ALT = ("Two panels with four labels each at the corners of a square. (a) X above Y on the left with an arrow F of "
       "degree n down, and M(X) above M(Y) on the right with an arrow F star up. (b) X above P^1 on the left with an "
       "arrow f down, and M(X) above C(f) on the right with an arrow up.")


def square(c, left, right, down, up):
    for x, names in ((0, left), (2.6, right)):
        c.label((x, 1.5), names[0], pos="center")
        c.label((x, 0), names[1], pos="center")
    c.arrow((0, 1.25), (0, 0.27), color="accent", width=1.0)
    c.arrow((2.6, 0.27), (2.6, 1.25), color="accent", width=1.0)
    c.label((0, 0.76), down, pos="left", size="footnotesize", gap=4)
    c.label((2.6, 0.76), up, pos="right", size="footnotesize", gap=4)
    c.segment((0.45, 1.5), (1.95, 1.5), color="muted", width=0.6, dash="dashed")
    c.segment((0.45, 0), (1.95, 0), color="muted", width=0.6, dash="dashed")


@figure("g6-acrv-dictionary", size=(FULL * 0.95, 1.5), panels=2, share=True, alt=ALT)
def plot(a, b):
    square(a, ("X", "Y"), (r"\mathcal{M}(X)", r"\mathcal{M}(Y)"), r"F, \ \deg F = n", "F^*")
    square(b, ("X", r"\mathbb{P}^1"), (r"\mathcal{M}(X)", r"\mathbb{C}(f)"), r"f, \ \deg f = n", r"\subseteq")
