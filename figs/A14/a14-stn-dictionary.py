"""A14, Chapter 3, fig:stn-dictionary. The dictionary of Stone duality as a table with a notion for a Boolean
algebra A on the left and the matching notion for its Stone space S(A) on the right. Checked against the text: each
row is proved in the chapter, at thm:stn-stone-space (elements), prop:stn-dictionary (filters, ideals, products),
exr:stn-atoms (atoms), thm:stn-maps (injective and surjective homomorphisms), exr:stn-subalgebras (subalgebras),
exr:stn-finite (finite algebras), exr:stn-metrizable (countable algebras) and prop:stn-complete (complete
algebras)."""

from mhb.figlib import figure

ROWS = [
    ("element", "clopen set"),
    ("filter", "closed set"),
    ("ideal", "open set"),
    ("atom", "isolated point"),
    ("injective homomorphism", "surjective continuous map"),
    ("surjective homomorphism", "embedding onto a closed subspace"),
    ("subalgebra", "quotient space"),
    (r"product $A \times B$", "disjoint union of two clopen copies"),
    ("finite algebra", "finite discrete space"),
    ("countable algebra", "metrizable space"),
    ("complete algebra", "extremally disconnected space"),
]
assert len(ROWS) == 11

ALT = ("A table of eleven rows. Left, for the algebra A; right, for the space S(A). Element: clopen set. Filter: "
       "closed set. Ideal: open set. Atom: isolated point. Injective homomorphism: surjective continuous map. "
       "Surjective homomorphism: embedding onto a closed subspace. Subalgebra: quotient space. Product A times B: "
       "disjoint union of two clopen copies. Finite algebra: finite discrete space. Countable algebra: metrizable "
       "space. Complete algebra: extremally disconnected space.")


@figure("a14-stn-dictionary", size=(4.6, 2.9), alt=ALT)
def dictionary(c):
    h = 0.3
    c.text((-1.6, h), "Boolean algebra $A$", size="footnotesize", color="accent")
    c.text((1.6, h), "Stone space $S(A)$", size="footnotesize", color="accent")
    c.segment((-3.2, h / 2), (3.2, h / 2), color="muted", width=0.4)
    c.segment((0, h), (0, -h * len(ROWS) + h / 2), color="muted", width=0.4)
    for i, (left, right) in enumerate(ROWS):
        y = -h * i
        c.text((-1.6, y), left, size="footnotesize")
        c.text((1.6, y), right, size="footnotesize")
