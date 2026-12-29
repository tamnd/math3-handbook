"""A14, Chapter 4, fig:prd-not-esakia. The Priestley space of ex:prd-not-esakia: the points x_n at 4n/(n + 1)
on a line, converging to x_infinity at 4, and the isolated point t above x_infinity, with a line for the only
strict relation x_infinity < t. The set down K = {x_infinity, t} for K = {t} is outlined. Checked by the asserts:
the points increase to 4, so they converge to x_infinity; the only strict relation is x_infinity < t; and the
points below t are exactly x_infinity and t."""

from mhb.figlib import figure

XS = [4 * n / (n + 1) for n in range(16)]
assert all(a < b for a, b in zip(XS, XS[1:])) and XS[-1] < 4

PTS = [f"x{n}" for n in range(16)] + ["xinf", "t"]
LT = {("xinf", "t")}
assert {(a, b) for a in PTS for b in PTS if (a, b) in LT} == {("xinf", "t")}
assert {a for a in PTS if a == "t" or (a, "t") in LT} == {"xinf", "t"}

ALT = ("Dots on a line labelled x 0, x 1, x 2, x 3 and more, closer and closer together, ending at a dot labelled "
       "x infinity. Above x infinity is a dot labelled t, joined to it by a short vertical line. A colored outline "
       "holds x infinity and t and is labelled down K, the set of the points below t.")


@figure("a14-prd-not-esakia", size=(3.8, 1.5), alt=ALT)
def not_esakia(c):
    c.segment((0, 0), (4, 0), color="muted", width=0.4)
    for n, x in enumerate(XS):
        c.point((x, 0), f"x_{{{n}}}" if n < 4 else None, pos="below", r=1.3, size="scriptsize")
    c.segment((4, 0), (4, 0.8), color="ink", width=0.6)
    c.point((4, 0), r"x_\infty", pos="below", r=1.7, size="scriptsize")
    c.point((4, 0.8), "t", pos="right", r=1.7, color="accent", size="scriptsize")
    c.rounded_rect(3.75, -0.42, 4.4, 1.05, 0.15, color="accent", width=0.5)
    c.label((3.75, 0.6), r"\mathord{\downarrow} K", pos="left", size="scriptsize", color="accent")
