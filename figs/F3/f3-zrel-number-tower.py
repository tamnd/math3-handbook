"""F3, Chapter 2, fig:zrel-number-tower. The number sets built in turn inside ZF: omega from infinity, Z as a
quotient of omega x omega, Q as a quotient of Z x Z*, and R as a set of Dedekind cuts, a subset of P(Q). Each arrow
names the operation of the step.

The program checks the two equivalence relations on small samples: (a, b) ~ (c, d) iff a + d = b + c gives the same
class for (2, 5) and (0, 3), and (a, b) ~ (c, d) iff ad = bc gives the same class for (1, 2) and (-3, -6).
"""

from mhb.figlib import FULL, figure, tint


def zrel(p, q):
    return p[0] + q[1] == p[1] + q[0]


def qrel(p, q):
    return p[0] * q[1] == p[1] * q[0]


assert zrel((2, 5), (0, 3)) and not zrel((2, 5), (3, 0))
assert qrel((1, 2), (-3, -6)) and not qrel((1, 2), (2, 1))

ALT = ("Four boxes in a row, labelled N = omega, Z, Q and R. Arrows join them from left to right. The arrow from N to "
       "Z says: pairs in omega times omega, then classes of the relation a + d = b + c. The arrow from Z to Q says: "
       "pairs in Z times Z without 0, then classes of ad = bc. The arrow from Q to R says: cuts, subsets of Q, so R "
       "is a subset of the power set of Q. Under the first box: from the axiom of infinity.")

BOXES = [(r"\mathbb{N} = \omega", 0.0), (r"\mathbb{Z}", 2.6), (r"\mathbb{Q}", 5.2), (r"\mathbb{R}", 7.8)]
STEPS = [r"(\omega \times \omega)/{\sim}", r"(\mathbb{Z} \times \mathbb{Z}^{*})/{\sim}",
         r"\text{cuts} \subseteq \mathcal{P}(\mathbb{Q})"]
RULES = [r"a + d = b + c", r"ad = bc", r"\text{separation}"]


@figure("f3-zrel-number-tower", size=(FULL, 1.25), alt=ALT)
def number_tower(c):
    for i, (name, x) in enumerate(BOXES):
        c.rounded_rect(x - 0.6, -0.32, x + 0.6, 0.32, 0.12, color="accent", width=0.7,
                       fill=tint("accent", 0.88))
        c.label((x, 0.0), name, pos="center")
    for i in range(3):
        x0, x1 = BOXES[i][1] + 0.62, BOXES[i + 1][1] - 0.62
        c.arrow((x0, 0.0), (x1, 0.0), width=0.6)
        c.label(((x0 + x1) / 2, 0.05), STEPS[i], pos="above", size="footnotesize")
        c.label(((x0 + x1) / 2, -0.05), RULES[i], pos="below", size="footnotesize", color="muted")
    c.label((0.0, -0.32), r"\text{infinity}", pos="below", size="footnotesize", color="muted")
