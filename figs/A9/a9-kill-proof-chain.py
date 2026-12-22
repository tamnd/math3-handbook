"""A9, Chapter 4, fig:kill-proof-chain. The steps of the proof of Cartan's criterion for solvability.

A diagram with no numbers: five boxes from the hypothesis to the claim, the result each step uses, and the converse.
"""

from mhb.figlib import FULL, figure, tint

STEPS = [r"$\operatorname{tr}(xy) = 0$ for $x \in [L, L]$, $y \in L$",
         r"$\operatorname{tr}(xz) = 0$ for $x \in [L, L]$, $z \in M$",
         r"every $x \in [L, L]$ is nilpotent",
         r"$[L, L]$ is a nilpotent Lie algebra",
         r"$L$ is solvable"]
WHY = ["the trace form is invariant", "the trace lemma, with Jordan-Chevalley", "Engel's theorem",
       r"$L/[L, L]$ is abelian"]
ALT = ("Five boxes from top to bottom, joined by arrows. tr(xy) = 0 for x in [L, L] and y in L. Then tr(xz) = 0 for x in "
       "[L, L] and z in M, because the trace form is invariant. Then every x in [L, L] is nilpotent, by the trace lemma "
       "with Jordan-Chevalley. Then [L, L] is a nilpotent Lie algebra, by Engel's theorem. Then L is solvable, since "
       "L/[L, L] is abelian. A box with a dashed border on the left, the converse by Lie's theorem, has a dashed arrow "
       "from the last box and one to the first box.")
W, BH, GAP = 2.5, 0.3, 0.25


@figure("a9-kill-proof-chain", size=(FULL, 2.8), alt=ALT)
def chain(c):
    tops = [-i * (BH + GAP) for i in range(5)]
    for y, s in zip(tops, STEPS):
        c.rounded_rect(0, y - BH, W, y, 0.05, fill=tint("accent", 0.85), color="accent", width=0.6)
        c.label((W / 2, y - BH / 2), s, pos="center", size="footnotesize", math=False)
    for y, s in zip(tops, WHY):
        c.arrow((W / 2, y - BH), (W / 2, y - BH - GAP), color="ink", width=0.7)
        c.label((W / 2 + 0.08, y - BH - GAP / 2), s, pos="right", size="footnotesize", math=False)
    a, b = tops[0] - BH / 2, tops[4] - BH / 2
    m, x = (a + b) / 2, -0.85
    c.rounded_rect(x - 0.5, m - 0.28, x + 0.5, m + 0.28, 0.05, color="muted", width=0.6, dash="dashed")
    c.text((x, m + 0.1), "the converse,", size="footnotesize")
    c.text((x, m - 0.1), "by Lie's theorem", size="footnotesize")
    c.path([(0, b), (x, b), (x, m - 0.28)], color="muted", width=0.6, dash="dashed", arrow="->")
    c.path([(x, m + 0.28), (x, a), (0, a)], color="muted", width=0.6, dash="dashed", arrow="->")
