"""F5, Chapter 9, fig:ginc-interpretations. Undecidable and decidable theories, joined by interpretations.

Left, in the shaded undecidable region: N with Q below it, Z with the commutative rings, Q with the fields. The
arrows are interpretations: N in Z by four squares (the formula of Section 9.5), Z in Q by Julia Robinson's
formula. Right, apart: Presburger arithmetic Pr on (N, 0, S, +, <) and the real field, both decidable. The program checks the four
squares on the numbers 0 to 200, the fact behind the first arrow, and that no negative integer is such a sum.
"""

from mhb.figlib import FULL, figure, tint

SQ = [a * a for a in range(15)]
SUMS = {a + b + c + e for a in SQ for b in SQ for c in SQ for e in SQ}
assert all(n in SUMS for n in range(201)) and min(SUMS) == 0

ALT = ("Left, a shaded region marked undecidable with three nodes from bottom to top: N with Q, Z with the "
       "commutative rings, and Q with the fields. An arrow marked four squares goes from N to Z, and an arrow "
       "marked J. Robinson from Z to Q. Right, a separate region marked decidable holds Presburger arithmetic "
       "Pr on (N, 0, S, +, <) and the real field (R, +, times).")


@figure("f5-ginc-interpretations", size=(FULL * 0.85, 2.0), alt=ALT)
def interpretations(c):
    c.view(-0.3, 10.5, -0.35, 3.3)
    c.rounded_rect(0.0, 0.0, 5.6, 3.15, 0.2, color="accent", width=0.5, fill=tint("accent", 0.92))
    c.text((0.2, 2.95), "undecidable", pos="below right", size="scriptsize", color="accent")
    nodes = [((2.0, 0.5), r"\mathfrak{N} \models \mathsf{Q}"), ((2.0, 1.5), r"(\mathbb{Z}, +, \cdot)"),
             ((2.0, 2.5), r"(\mathbb{Q}, +, \cdot)")]
    for p, t in nodes:
        c.label(p, t, pos="center", size="scriptsize")
    c.label((3.0, 1.5), r"\text{rings}", pos="right", size="tiny", color="muted")
    c.label((3.0, 2.5), r"\text{fields}", pos="right", size="tiny", color="muted")
    c.arrow((2.0, 0.72), (2.0, 1.28), width=0.5)
    c.label((2.0, 1.0), r"\text{four squares}", pos="left", size="tiny", color="muted")
    c.arrow((2.0, 1.72), (2.0, 2.28), width=0.5)
    c.label((2.0, 2.0), r"\text{J. Robinson}", pos="left", size="tiny", color="muted")
    c.rounded_rect(6.4, 0.6, 10.3, 2.6, 0.2, color="muted", width=0.5)
    c.text((6.6, 2.4), "decidable", pos="below right", size="scriptsize", color="muted")
    c.label((8.35, 1.55), r"\mathsf{Pr} : (\mathbb{N}, 0, S, +, <)", pos="center", size="scriptsize")
    c.label((8.35, 1.0), r"(\mathbb{R}, +, \cdot)", pos="center", size="scriptsize")
