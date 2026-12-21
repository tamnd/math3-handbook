"""F6, Chapter 13, fig:ctml-notation. The notation of the book against the notation of Mathlib.

(a) Twelve notions of Chapters 1 to 6 in three columns: the notion, the notation of the book, and the notation of
Lean. The program checks that the rows cover each of Chapters 1 to 6 and that the composite reverses the order.
"""

from mhb.figlib import FULL, figure

from _f6 import compose

ROWS = [
    (1, "morphism", r"f \colon X \to Y", r"\mathtt{f : X} ⟶ \mathtt{Y}"),
    (1, "composite", r"g \circ f", r"\mathtt{f} ≫ \mathtt{g}"),
    (1, "identity", r"1_X", r"𝟙\ \mathtt{X}"),
    (1, "opposite category", r"\mathcal{C}^{\mathrm{op}}", r"\mathtt{C}^{\mathtt{op}}"),
    (2, "functor", r"F \colon \mathcal{C} \to \mathcal{D}", r"\mathtt{F : C} \mathrel{\vcenter{\offinterlineskip\hbox{$\rightharpoonup$}\vskip-0.45ex\hbox{$\rightharpoondown$}}} \mathtt{D}"),
    (2, "value at an object", r"F X", r"\mathtt{F.obj\ X}"),
    (2, "value at a morphism", r"F f", r"\mathtt{F.map\ f}"),
    (2, "natural transformation", r"\alpha \colon F \Rightarrow G", r"\alpha \mathtt{\ : F} ⟶ \mathtt{G}"),
    (3, "equivalence", r"\mathcal{C} \simeq \mathcal{D}", r"\mathtt{C} ≌ \mathtt{D}"),
    (4, "Yoneda embedding", r"y", r"\mathtt{yoneda}"),
    (5, "limit", r"\lim F", r"\mathtt{limit\ F}"),
    (6, "adjunction", r"F \dashv G", r"\mathtt{F} ⊣ \mathtt{G}"),
]
assert len(ROWS) == 12 and {r[0] for r in ROWS} == set(range(1, 7))

# f ≫ g is g ∘ f: first f, then g.
f, g = {0: 1, 1: 0}, {0: "a", 1: "b"}
assert compose(g, f) == {0: "b", 1: "a"}

ALT = ("A table of twelve rows and three columns: the notion, the notation of the book and the notation of Lean. "
       "The rows are morphism, composite, identity, opposite category, functor, value at an object, value at a "
       "morphism, natural transformation, equivalence, Yoneda embedding, limit and adjunction.")

DY = 0.36


@figure("f6-ctml-notation", size=(FULL, 2.4), alt=ALT)
def notation(a):
    xs = (0.0, 4.2, 7.4)
    for x, head in zip(xs, ("notion", "book", "Lean")):
        a.text((x, 0.0), r"\textbf{" + head + "}", pos="right", size="scriptsize")
    a.segment((0.0, -0.2), (10.2, -0.2), color="light")
    for k, (_, notion, book, lean) in enumerate(ROWS):
        y = -DY * (k + 1)
        a.text((xs[0], y), notion, pos="right", size="scriptsize", color="muted")
        a.label((xs[1], y), book, pos="right", size="scriptsize")
        a.label((xs[2], y), lean, pos="right", size="scriptsize", color="accent")
