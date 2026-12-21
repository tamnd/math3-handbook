"""F5, Chapter 14, fig:pnp-classes. P, NP, the decidable sets and the c.e. sets as nested regions.

The sample sets are placed by the results of the chapter and of D12: the palindromes and BH in P
(prop:turm-palindromes, prop:pnp-bounded-halting-decidable), SAT NP-complete (thm:ckl-cook-levin), Presburger
arithmetic decidable and not in NP (thm:pa-presburger-complete, and fischer1974 as cited in sec:pnp-link-classes), K c.e.
and not decidable, and its complement outside the c.e. sets. The program checks one fact with numbers: Pal (f5kit)
takes 16 steps on 0110, so the word of exr:pnp-bh with the bound 1^16 is in BH and the one with 1^10 is not.
"""

from f5kit import PAL, tm_run

from mhb.figlib import FULL, figure, tint

assert len(tm_run(PAL, "q0", "0110")) - 1 == 16

ALT = ("Four nested rounded regions inside a frame marked all sets. The innermost is P, with the palindromes and "
       "BH. Around it NP, with SAT marked NP-complete. Around that the decidable sets, with Presburger arithmetic. "
       "The outermost is the c.e. sets, with K. Outside it, inside the frame, the complement of K.")

REGIONS = [  # x0, y0, x1, y1, name, fill
    (0.0, 0.0, 9.9, 3.6, r"\text{c.e.}", 0.95),
    (0.3, 0.3, 7.8, 3.1, r"\text{decidable}", 0.9),
    (0.6, 0.6, 5.6, 2.55, r"\text{NP}", 0.84),
    (0.9, 0.9, 3.3, 2.0, r"\text{P}", 0.74),
]


@figure("f5-pnp-classes", size=(FULL, 2.0), alt=ALT)
def classes(c):
    c.view(-0.3, 11.8, -0.3, 4.35)
    c.rounded_rect(-0.2, -0.2, 11.7, 4.25, 0.2, color="muted", width=0.5)
    c.label((-0.05, 4.1), r"\text{all sets}", pos="below right", size="scriptsize", color="muted")
    for x0, y0, x1, y1, name, k in REGIONS:
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="ink", width=0.6, fill=tint("accent", k))
        c.label((x1 - 0.1, y1 - 0.05), name, pos="below left", size="footnotesize")
    c.label((1.95, 1.42), r"\text{palindromes}", pos="center", size="scriptsize")
    c.label((1.95, 1.15), r"\mathrm{BH}", pos="center", size="scriptsize")
    c.label((4.45, 1.5), r"\text{SAT}", pos="center", size="footnotesize")
    c.label((4.45, 1.1), r"\text{NP-complete}", pos="center", size="scriptsize", color="muted")
    c.label((6.7, 1.5), r"\text{Presburger}", pos="center", size="scriptsize")
    c.label((8.85, 1.5), "K", pos="center", size="footnotesize")
    c.label((10.8, 1.5), r"\overline{K}", pos="center", size="footnotesize")
