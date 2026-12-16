"""F3, Chapter 11, fig:stl-opening. The four ways of this chapter to talk about size in Lean.

Four boxes: Set (a predicate on a type), Cardinal (types up to equivalence), Ordinal (well-orders up to
isomorphism) and ZFSet (pre-sets up to extensional equality). Under each box, the Lean term of one example.
"""

from mhb.figlib import FULL, figure, tint

BOXES = [
    (r"\mathtt{Set}\ \alpha", r"\alpha \to \mathtt{Prop}", r"\{n \mid n \,\%\, 2 = 0\}"),
    (r"\mathtt{Cardinal}", r"\text{types up to } \simeq", r"\#\mathbb{N} = \aleph_0"),
    (r"\mathtt{Ordinal}", r"\text{well-orders up to } \simeq_r", r"\mathtt{type}\,(<) = \omega"),
    (r"\mathtt{ZFSet}", r"\text{pre-sets up to } \approx", r"\emptyset \in \mathtt{omega}"),
]
W, GAP = 2.4, 0.35
assert len(BOXES) == 4

ALT = ("Four boxes in a row. The first is labelled Set alpha, a predicate alpha to Prop, with the example of the set "
       "of even numbers. The second is labelled Cardinal, types up to equivalence, with the example #N = aleph 0. The "
       "third is Ordinal, well-orders up to order isomorphism, with type of < on N equal to omega. The fourth is "
       "ZFSet, pre-sets up to extensional equality, with the empty set a member of omega.")


@figure("f3-stl-opening", size=(FULL * 0.95, 1.3), alt=ALT)
def opening(c):
    for i, (name, what, ex) in enumerate(BOXES):
        x0 = i * (W + GAP)
        c.rounded_rect(x0, 0, x0 + W, 1.4, 0.12, color="accent", width=0.6, fill=tint("accent", 0.92))
        c.label((x0 + W / 2, 1.05), name, pos="center", size="footnotesize", color="accent")
        c.label((x0 + W / 2, 0.65), what, pos="center", size="scriptsize")
        c.label((x0 + W / 2, 0.28), ex, pos="center", size="scriptsize", color="muted")
