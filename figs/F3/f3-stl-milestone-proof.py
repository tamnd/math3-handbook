"""F3, Chapter 11, fig:stl-milestone-proof. The chain of Mathlib lemmas that proves 2^aleph_0 /= aleph_omega.

Top to bottom: lt_cof_ord_power gives aleph_0 < cf(2^aleph_0); the assumption turns it into aleph_0 < cf(aleph_omega);
ord_aleph, cof_omega with isSuccLimit_omega0, and cof_omega0 turn the right side into aleph_0; lt_irrefl closes it.
"""

from mhb.figlib import FULL, figure, tint

STEPS = [
    (r"\aleph_0 < \operatorname{cf}(2^{\aleph_0})", r"\mathtt{lt\_cof\_ord\_power}"),
    (r"\aleph_0 < \operatorname{cf}(\aleph_\omega)", r"\text{assume } 2^{\aleph_0} = \aleph_\omega"),
    (r"\aleph_0 < \operatorname{cf}(\omega_\omega)", r"\mathtt{ord\_aleph}"),
    (r"\aleph_0 < \operatorname{cf}(\omega)", r"\mathtt{cof\_omega},\ \mathtt{isSuccLimit\_omega0}"),
    (r"\aleph_0 < \aleph_0", r"\mathtt{cof\_omega0}"),
    (r"\text{false}", r"\mathtt{lt\_irrefl}"),
]
DY = 0.62
assert len(STEPS) == 6

ALT = ("Six boxes in a column joined by arrows, each arrow labelled with the Mathlib lemma that gives the step. From "
       "the top: aleph 0 < cf of 2 to the aleph 0, by lt_cof_ord_power; aleph 0 < cf of aleph omega, by the "
       "assumption; aleph 0 < cf of omega omega, by ord_aleph; aleph 0 < cf of omega, by cof_omega and "
       "isSuccLimit_omega0; aleph 0 < aleph 0, by cof_omega0; and false, in colour, by lt_irrefl.")


@figure("f3-stl-milestone-proof", size=(FULL * 0.75, 2.9), alt=ALT)
def milestone_proof(c):
    for i, (claim, why) in enumerate(STEPS):
        y = -i * DY
        last = i == len(STEPS) - 1
        col = "accent" if last else "ink"
        c.rounded_rect(-1.3, y - 0.2, 1.3, y + 0.2, 0.08, color=col, width=0.6,
                       fill=tint("accent", 0.85 if last else 0.96))
        c.label((0, y), claim, pos="center", size="footnotesize", color=col)
        if i == 0:
            c.label((1.4, y), why, pos="right", size="scriptsize", color="muted")
        else:
            c.arrow((0, y + DY - 0.2), (0, y + 0.2), color="muted", width=0.5)
            c.label((0.1, y + DY / 2), why, pos="right", size="scriptsize", color="muted")
