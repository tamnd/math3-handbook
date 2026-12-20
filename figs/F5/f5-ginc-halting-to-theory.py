"""F5, Chapter 9, fig:ginc-halting-to-theory. A theory that refuted kappa(e) for every e outside K would decide K.

The left column is a number e; the middle box lists the theorems of T; the two exits are kappa(e) found, so e in K,
and not kappa(e) found, so e not in K. The lower exit is crossed: by Sigma_1-completeness the upper one always
fires for e in K, and the decider it would give contradicts the undecidability of K. The program checks the case
analysis: with both exits complete and T consistent, the procedure would answer e in K exactly when e is in K.
"""

from f5kit import box

from mhb.figlib import FULL, figure

for in_k in (True, False):
    proves_kappa = in_k                 # Sigma_1-completeness, and soundness for kappa
    proves_not_kappa = not in_k         # the assumption that the figure refutes
    answer = proves_kappa and not proves_not_kappa
    assert answer == in_k

ALT = ("A number e enters a box that lists the theorems of T. Two arrows leave the box. The upper one, marked kappa "
       "of e found, leads to e in K, and a note says that Q proves kappa of e for every e in K. The lower one, "
       "marked not kappa of e found, leads to e not in K, and is crossed out: if it always fired, K would be "
       "decidable.")


@figure("f5-ginc-halting-to-theory", size=(FULL * 0.9, 1.7), alt=ALT)
def halting_to_theory(c):
    c.view(-0.6, 10.6, -1.6, 1.25)
    c.label((0.0, 0.0), "e", pos="center", size="small")
    c.arrow((0.25, 0.0), (1.15, 0.0), width=0.5)
    box(c, 1.2, -0.45, 4.2, 0.45, "list the theorems of T", size="scriptsize")
    c.arrow((4.25, 0.15), (6.4, 0.75), width=0.5, color="accent")
    c.label((5.3, 0.5), r"\kappa(\bar{e})", pos="above left", size="scriptsize", color="accent")
    c.label((6.5, 0.75), r"e \in K", pos="right", size="scriptsize", color="accent")
    c.label((6.5, 0.3), r"\mathsf{Q} \vdash \kappa(\bar{e}) \text{ for each } e \in K", pos="right", size="tiny",
            color="muted")
    c.arrow((4.25, -0.15), (6.4, -0.75), width=0.5, dash="dashed")
    c.label((5.0, -0.45), r"\neg \kappa(\bar{e})", pos="below left", size="scriptsize")
    c.label((6.5, -0.75), r"e \notin K", pos="right", size="scriptsize")
    c.segment((5.55, -0.35), (5.95, -0.75), color="accent", width=0.8)
    c.segment((5.55, -0.75), (5.95, -0.35), color="accent", width=0.8)
    c.label((6.5, -1.2), r"\text{always? then } K \text{ is decidable}", pos="right", size="tiny", color="muted")
