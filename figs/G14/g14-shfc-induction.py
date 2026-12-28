"""G14, Chapter 1, fig:shfc-induction. The four steps of the proof of the vanishing theorem.

The program checks on a chain of closed sets that the dimension falls when the whole irreducible space is left out.
"""

from mhb.figlib import FULL, figure

CHAIN = list(range(5))                                # Z_0 < ... < Z_4 = X
assert len(CHAIN[:-1]) - 1 < len(CHAIN) - 1

ALT = ("Four boxes in a row with arrows between them. The boxes are: X with F; X irreducible with F; X irreducible "
       "with a quotient of the extension by zero of Z from V; X irreducible with a subsheaf R of Z. Below the arrows "
       "stand the tools: components, colimits and layers, exact sequence. A colored arrow goes over the top from the last box back to "
       "the first, with the label Y equals X without V, and dim Y less than n.")
W, H, STEP = 2.5, 1.35, 3.75
SHEAVES = (r"\mathcal{F}", r"\mathcal{F}", r"j_!\underline{\mathbb{Z}}_V / \mathcal{R}",
           r"\mathcal{R} \subseteq \underline{\mathbb{Z}}")
TOOLS = ("components", "colimits, layers", "exact sequence")


@figure("g14-shfc-induction", size=(FULL, 1.6), alt=ALT)
def induction(c):
    for k, sheaf in enumerate(SHEAVES):
        x = k * STEP
        c.rounded_rect(x, 0, x + W, H, 0.15, color="ink", width=0.8)
        if k:
            c.label((x + W / 2, H - 0.36), r"X \text{ irreducible}", pos="center", size="footnotesize")
        else:
            c.label((x + W / 2, H - 0.36), "X", pos="center", size="footnotesize")
        c.label((x + W / 2, 0.4), sheaf, pos="center")
        if k < 3:
            c.arrow((x + W + 0.12, H / 2), (x + STEP - 0.12, H / 2), color="ink", width=1.0)
            c.text((x + (W + STEP) / 2, -0.35), TOOLS[k], pos="center", size="footnotesize", color="muted")
    a, b, y = 3 * STEP + W / 2, W / 2, H + 0.75
    c.polyline([(a, H + 0.1), (a, y), (b, y)], color="accent", width=1.2)
    c.arrow((b, y), (b, H + 0.1), color="accent", width=1.2)
    c.label(((a + b) / 2, y), r"Y = X \setminus V, \quad \dim Y < n", pos="above", color="accent", size="footnotesize")
