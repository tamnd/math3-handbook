"""A14, Chapter 5, fig:ogh-halves. Lemma ogh-halves in (Q, +) with g = 1 and h = 1/3: the pieces h = 1/3 and
g - h = 2/3 are marked by braces, and f = min(h, g - h) = 1/3 has 2f = 2/3 <= g. Checked by the asserts with exact
fractions."""

from fractions import Fraction as Q

from mhb.figlib import figure

G, H = Q(1), Q(1, 3)
F = min(H, G - H)
assert F == Q(1, 3) and 2 * F <= G and F > 0

ALT = ("A number line from 0 to 1 with ticks at 0, one third, two thirds and 1. A brace under 0 to one third is "
       "labelled h, a brace under one third to 1 is labelled g minus h. Above the line, f is marked at one third and "
       "2f at two thirds in color.")


@figure("a14-ogh-halves", size=(4.2, 1.3), alt=ALT)
def halves(c):
    s = 4.0
    c.segment((0, 0), (s, 0), color="ink", width=0.6)
    for v, t in ((0, "0"), (H, r"\tfrac{1}{3}"), (2 * H, r"\tfrac{2}{3}"), (G, "1 = g")):
        c.tick((float(v) * s, 0), (0, 1), length=4)
        c.label((float(v) * s, 0), t, pos="above", size="scriptsize", gap=4)
    c.brace((float(H) * s, -0.12), (0, -0.12), label="h", size="scriptsize")
    c.brace((float(G) * s, -0.12), (float(H) * s, -0.12), label="g - h", size="scriptsize")
    c.point((float(F) * s, 0), r=2.0, color="accent")
    c.point((float(2 * F) * s, 0), r=2.0, color="accent")
    c.label((float(F) * s, 0.42), "f", pos="center", color="accent", size="scriptsize")
    c.label((float(2 * F) * s, 0.42), "2f", pos="center", color="accent", size="scriptsize")
