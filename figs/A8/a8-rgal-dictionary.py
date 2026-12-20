"""A8, Chapter 1, fig:rgal-dictionary. The dictionary between representations of G over k and k[G]-modules.

The program lists the seven pairs of words of the theorem, in the order of the caption, and checks that both columns
have seven entries and that no word appears twice in a column. It draws the pairs as boxes joined by arrows in both
directions.
"""

from mhb.figlib import FULL, figure

PAIRS = [
    ("representation", "module"),
    ("intertwining map", "homomorphism"),
    ("equivalence", "isomorphism"),
    ("subrepresentation", "submodule"),
    ("irreducible representation", "simple module"),
    ("direct sum", "direct sum"),
    ("regular representation", "the module k[G]"),
]
assert len(PAIRS) == 7
assert len({a for a, _ in PAIRS}) == 7 and len({b for _, b in PAIRS}) == 7

ALT = ("Two columns of seven boxes joined row by row with arrows in both directions. Left, under the heading "
       "representations of G: representation, intertwining map, equivalence, subrepresentation, irreducible "
       "representation, direct sum, regular representation. Right, under the heading k G modules: module, "
       "homomorphism, isomorphism, submodule, simple module, direct sum, the module k G.")


@figure("a8-rgal-dictionary", size=(FULL, 2.6), alt=ALT)
def dictionary(c):
    w, h, gap = 4.6, 0.5, 0.68
    xl, xr = 0.0, 7.4
    c.text((xl + w / 2, 0.7), r"representations of $G$", size="small")
    c.text((xr + w / 2, 0.7), r"$k[G]$-modules", size="small")
    for i, (a, b) in enumerate(PAIRS):
        y = -i * gap
        for x0, words in ((xl, a), (xr, b)):
            c.rounded_rect(x0, y - h / 2, x0 + w, y + h / 2, 0.12, color="accent", width=0.6, fill="accent!8")
            c.text((x0 + w / 2, y), words.replace("k[G]", r"$k[G]$"), size="footnotesize")
        c.arrow((xl + w + 0.25, y), (xr - 0.25, y), color="muted", width=0.6, both=True)
