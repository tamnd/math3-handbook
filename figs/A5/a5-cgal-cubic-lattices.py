"""A5, Chapter 10, fig:cgal-cubic-lattices. Where the square root of the discriminant sits, for two cubics.

For an irreducible cubic f with splitting field L and group G, the fixed field of G cap A_3 is Q(sqrt Delta).
x^3 - 3x + 1 has Delta = 81 = 9^2, so sqrt Delta lies in Q, G = A_3 and L = Q(alpha) has degree 3.
x^3 - 2 has Delta = -108 = (6 sqrt(-3))^2, so Q(sqrt Delta) = Q(sqrt(-3)) has degree 2, G = S_3 and the fixed
field of A_3 is Q(sqrt(-3)) = Q(omega). The program checks both discriminants with the formula -4p^3 - 27q^2.
"""

from math import isqrt

from mhb.figlib import figure


def disc(p, q):
    return -4 * p ** 3 - 27 * q ** 2


assert disc(-3, 1) == 81 and isqrt(81) ** 2 == 81
assert disc(0, -2) == -108 == 36 * (-3)

ALT = ("Two pairs of lattices. Left, for x cubed minus 3x plus 1: the group A_3 below the trivial group, joined by "
       "an edge of index 3, beside the field Q below L equal to Q of alpha, joined by an edge of degree 3; the "
       "note says the square root of Delta is 9, a rational number. Right, for x cubed minus 2: S_3, then A_3, then "
       "the trivial group, with indices 2 and 3, beside Q, then Q of the square root of minus 3, then L, with "
       "degrees 2 and 3; the note says the square root of Delta is 6 times the square root of minus 3. The pair "
       "A_3 and the field of the square root of Delta is drawn in the accent colour in both.")

H = 0.17


def chain(c, x, names, ys, labs, hot):
    for i in range(len(ys) - 1):
        c.segment((x, ys[i] + H), (x, ys[i + 1] - H), color="muted", width=0.6)
        c.label((x, (ys[i] + ys[i + 1]) / 2), str(labs[i]), pos="center", size="scriptsize", color="muted",
                halo=True)
    for i, (n, y) in enumerate(zip(names, ys)):
        c.label((x, y), n, pos="center", size="footnotesize", color="accent" if i == hot else "ink")


@figure("a5-cgal-cubic-lattices", size=(5.3, 2.5), alt=ALT)
def lattices(c):
    # left: x^3 - 3x + 1, G = A_3; the field of sqrt(Delta) is Q itself
    chain(c, -2.6, [r"A_3", r"\{1\}"], [0, 2], [3], 0)
    chain(c, -1.4, [r"\mathbb{Q}", r"L=\mathbb{Q}(\alpha)"], [0, 2], [3], 0)
    c.arrow((-2.35, 0), (-1.7, 0), color="accent", both=True)
    c.label((-2.0, 2.55), r"x^3-3x+1", pos="center", size="footnotesize")
    c.label((-2.0, -0.5), r"\sqrt{\Delta}=9\in\mathbb{Q}", pos="center", size="scriptsize", color="accent")
    # right: x^3 - 2, G = S_3; A_3 fixes Q(sqrt(-3))
    chain(c, 1.2, [r"S_3", r"A_3", r"\{1\}"], [0, 0.8, 2], [2, 3], 1)
    chain(c, 2.5, [r"\mathbb{Q}", r"\mathbb{Q}(\sqrt{-3})", r"L"], [0, 0.8, 2], [2, 3], 1)
    c.arrow((1.5, 0.8), (1.95, 0.8), color="accent", both=True)
    c.label((1.85, 2.55), r"x^3-2", pos="center", size="footnotesize")
    c.label((1.85, -0.5), r"\sqrt{\Delta}=6\sqrt{-3}", pos="center", size="scriptsize", color="accent")
