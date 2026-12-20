"""F5, Chapter 10, fig:ahier-prefixes. A prefix, its blocks and its level, and the contracted prefix.

The top row is the prefix exists x1 exists x2 forall y1 forall y2 exists z of the text with one box for each block of
like quantifiers; alg:ahier-classify counts the blocks. The bottom row is the prefix after contraction, with one
quantifier on the pair code of each block. The program checks that the prefix has 3 blocks and the level Sigma_3,
and that the contracted prefix has the same level.
"""

from f5ahier import blocks, classify

from mhb.figlib import FULL, figure, tint

PREFIX = "EEAAE"
VARS = ["x_1", "x_2", "y_1", "y_2", "z"]
BLOCKS = blocks(PREFIX)
assert len(BLOCKS) == 3 and classify(PREFIX) == ("Sigma", 3)
SHORT = "".join(PREFIX[b[0]] for b in BLOCKS)
assert SHORT == "EAE" and classify(SHORT) == classify(PREFIX)
CONTRACTED = [r"\exists w", r"\forall v", r"\exists z"]

ALT = ("Top: the prefix exists x1, exists x2, forall y1, forall y2, exists z, with a box around each of the three "
       "blocks, numbered 1, 2, 3, and an arrow to Sigma_3. Bottom: the contracted prefix exists w, forall v, "
       "exists z, with w the pair code of x1 and x2 and v that of y1 and y2, also Sigma_3.")

STEP = 1.25


def q(i):
    return (r"\exists " if PREFIX[i] == "E" else r"\forall ") + VARS[i]


@figure("f5-ahier-prefixes", size=(FULL * 0.75, 1.6), alt=ALT)
def prefixes(c):
    c.view(-0.6, 8.4, -2.3, 1.1)
    for k, b in enumerate(BLOCKS):
        x0, x1 = b[0] * STEP - 0.5, b[-1] * STEP + 0.5
        c.rounded_rect(x0, -0.32, x1, 0.32, 0.1, color="accent", width=0.5, fill=tint("accent", 0.9))
        c.label(((x0 + x1) / 2, 0.32), str(k + 1), pos="above", size="scriptsize", color="accent")
        for i in b:
            c.label((i * STEP, 0.0), q(i), pos="center", size="footnotesize")
    end = 4 * STEP + 0.7
    c.arrow((end, 0.0), (end + 1.1, 0.0), width=0.5)
    c.label((end + 1.2, 0.0), r"\Sigma_3", pos="right", size="footnotesize", color="accent")
    for k, b in enumerate(BLOCKS):
        x = (b[0] + b[-1]) / 2 * STEP
        c.arrow((x, -0.4), (x, -1.15), width=0.4, color="muted")
        c.label((x, -1.5), CONTRACTED[k], pos="center", size="footnotesize")
    c.label((0.5 * STEP, -2.0), r"w = \pi(x_1, x_2)", pos="center", size="scriptsize", color="muted")
    c.label((2.5 * STEP, -2.0), r"v = \pi(y_1, y_2)", pos="center", size="scriptsize", color="muted")
    c.arrow((end, -1.5), (end + 1.1, -1.5), width=0.5)
    c.label((end + 1.2, -1.5), r"\Sigma_3", pos="right", size="footnotesize", color="accent")
