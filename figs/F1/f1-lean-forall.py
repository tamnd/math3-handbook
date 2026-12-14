"""F1, Chapter 2, fig:quant-lean-forall. A proof of forall n, P n as a function from numbers to proofs.

Each natural number n on the left goes by an arrow to a box "a proof of P n" on the right. Below, the proof of an
exists statement is a pair of a witness and a proof. The program only checks the layout counts.
"""

from mhb.figlib import WIDE, figure, tint

NS = [0, 1, 2, 3]
assert len(NS) == 4

ALT = ("Left: the numbers 0, 1, 2, 3 and dots below them. Right: boxes labelled a proof of P 0, a proof of P 1, a proof "
       "of P 2, a proof of P 3, and dots. Arrows go from each number to its box, and above the arrows the label h "
       "colon for all n, P n. Below: a box split in two, the witness 7 and a proof of 7 times 7 equals 49, labelled "
       "a proof of there exists n with n times n equal to 49.")


@figure("f1-lean-forall", size=(WIDE, 2.4), alt=ALT)
def lean_forall(c):
    dy = 0.42
    for k, n in enumerate(NS):
        y = -dy * k
        c.label((0, y), str(n), pos="center")
        c.rounded_rect(2.0, y - 0.15, 3.6, y + 0.15, 0.06, color="ink", width=0.6, fill=tint("accent", 0.85))
        c.text((2.8, y), f"a proof of $P\\,{n}$", pos="center", size="footnotesize")
        c.arrow((0.2, y), (1.95, y), color="accent")
    c.label((0, -dy * 4 + 0.08), r"\vdots", pos="center")
    c.label((2.8, -dy * 4 + 0.08), r"\vdots", pos="center")
    c.label((1.05, 0.38), r"h : \forall n, \; P\,n", pos="center", size="footnotesize", color="accent")
    y = -dy * 5.4
    c.rounded_rect(0.7, y - 0.17, 3.3, y + 0.17, 0.06, color="ink", width=0.6)
    c.segment((1.4, y - 0.17), (1.4, y + 0.17), color="ink", width=0.6)
    c.text((1.05, y), "7", pos="center", size="footnotesize")
    c.text((2.35, y), r"a proof of $7 \cdot 7 = 49$", pos="center", size="footnotesize")
    c.text((2.0, y - 0.35), r"a proof of $\exists n, \; n \cdot n = 49$: a pair", pos="center", size="footnotesize")
