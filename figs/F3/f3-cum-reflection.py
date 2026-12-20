"""F3, Chapter 10, fig:cum-reflection. A formula reflected at a club of stages.

Each row of the proof, beta_0 < beta_1 < ..., climbs to a limit alpha where V_alpha reflects phi. Three such limits
are drawn, and their supremum also reflects phi.
"""

from mhb.figlib import FULL, figure

STARTS = [0.3, 3.1, 5.9]
LIMS = [2.6, 5.4, 8.0]
SUP = 9.4
K = 8


def seq(a, b):
    return [b - (b - a) * 0.6 ** k for k in range(K)]


SEQS = [seq(a, b) for a, b in zip(STARTS, LIMS)]
assert all(s[i] < s[i + 1] < b for s, b in zip(SEQS, LIMS) for i in range(K - 1)) and LIMS[-1] < SUP

ALT = ("A horizontal line of ordinals, labelled Ord at the right end. Three increasing sequences of small dots, "
       "labelled beta_0, beta_1, beta_2 for the first one, crowd towards three points alpha_1, alpha_2, alpha_3, which "
       "are ringed dots in colour; V_alpha reflects phi at each. After a gap with dots, a ringed point in colour "
       "labelled sup also reflects phi.")


@figure("f3-cum-reflection", size=(FULL * 0.9, 1.2), alt=ALT)
def reflection(c):
    c.arrow((0, 0), (10.2, 0), color="muted", width=0.5)
    c.label((10.2, 0), r"\mathrm{Ord}", pos="right", size="footnotesize")
    for i, (s, b) in enumerate(zip(SEQS, LIMS)):
        for x in s:
            c.point((x, 0), r=1.2, color="ink")
        c.point((b, 0), r=2.0, color="accent")
        c.circle((b, 0), 0.13, color="accent", width=0.6)
        c.label((b, 0), rf"\alpha_{i + 1}", pos="above", size="footnotesize", color="accent", gap=5.0)
    for j, name in enumerate([r"\beta_0", r"\beta_1", r"\beta_2"]):
        c.label((SEQS[0][j], 0), name, pos="below", size="scriptsize")
    c.label((8.7, 0), r"\cdots", pos="above", color="muted")
    c.point((SUP, 0), r=2.0, color="accent")
    c.circle((SUP, 0), 0.13, color="accent", width=0.6)
    c.label((SUP, 0), r"\sup", pos="above", size="footnotesize", color="accent", gap=5.0)
    c.label((5.2, -0.5), r"V_\alpha \text{ reflects } \varphi \text{ at each ringed point}", pos="center", size="scriptsize",
            color="accent")
