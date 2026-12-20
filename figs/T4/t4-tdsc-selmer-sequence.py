"""T4, Chapter 5, fig:tdsc-selmer-sequence.

The Selmer sequence 0 -> E(Q)/2E(Q) -> S^(2)(E/Q) -> Sha[2] -> 0 as three boxes joined by arrows. The left box is
delta(E(Q)), the pairs hit by rational points; the middle box is the Selmer group, the pairs whose covering passes
every local test; the right box is Sha[2], the locally soluble coverings with no rational point, up to the left box.
Under each box is its size for E_17 : y^2 = x^3 - 289x, where the rank is 0: 4, 16 and 4.

The method: the program checks that the sizes multiply as the exactness of the sequence requires, 16 = 4 * 4, and
that 4 = 2^(0 + 2) for rank 0.
"""

from mhb.figlib import FULL, figure

R17, SEL17 = 0, 16
IMG17 = 2 ** (R17 + 2)
SHA17 = SEL17 // IMG17
assert IMG17 == 4 and SHA17 == 4 and IMG17 * SHA17 == SEL17

ALT = ("Three rounded boxes in a row joined by arrows, with 0 at each end. The left box reads E(Q)/2E(Q), the "
       "pairs hit by rational points. The middle box reads S^(2)(E/Q), the pairs that pass every local test. The "
       "right box reads Sha[2], the locally soluble coverings with no rational point. Under the boxes, the sizes "
       "for n = 17: 4, 16 and 4.")

BOXES = [(0.0, r"$E(\mathbb{Q})/2E(\mathbb{Q})$", ["pairs hit by", "rational points"], IMG17),
         (4.2, r"$S^{(2)}(E/\mathbb{Q})$", ["pairs passing", "every local test"], SEL17),
         (8.4, "Ш[2]", ["coverings with", "no rational point"], SHA17)]


@figure("t4-tdsc-selmer-sequence", size=(FULL, 1.55), aspect="equal", alt=ALT)
def selmer_sequence(c):
    c.view(-1.5, 12.9, -1.15, 1.75)
    w = 3.0
    for x0, title, words, size in BOXES:
        c.rounded_rect(x0, -0.45, x0 + w, 1.45, 0.2, color="muted", width=0.6)
        c.text((x0 + w / 2, 1.1), title, pos="center")
        c.text((x0 + w / 2, 0.55), words[0], pos="center", size="footnotesize", color="muted")
        c.text((x0 + w / 2, 0.15), words[1], pos="center", size="footnotesize", color="muted")
        c.text((x0 + w / 2, -0.45), rf"{size} for $n = 17$", pos="below", size="footnotesize")
    c.label((-1.0, 0.5), "0", pos="center")
    c.arrow((-0.75, 0.5), (-0.1, 0.5))
    for x0, _, _, _ in BOXES[:-1]:
        c.arrow((x0 + w + 0.1, 0.5), (x0 + 4.1, 0.5))
    c.arrow((8.4 + w + 0.1, 0.5), (8.4 + w + 0.75, 0.5))
    c.label((8.4 + w + 1.0, 0.5), "0", pos="center")
