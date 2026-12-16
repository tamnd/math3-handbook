"""F3, Chapter 7, fig:cho-weak-forms. AC, DC and countable choice, and the statements each one proves.

AC implies DC, and DC implies countable choice, over ZF. Beside each principle the figure lists a statement that it
proves and that Section 7.6 or 7.5 gives.
"""

from mhb.figlib import FULL, figure, tint

ROWS = [("AC", "well-orders, Zorn's lemma, bases of each vector space"),
        ("DC", "well-founded if and only if no descending sequence"),
        ("CC", "a countable union of countable sets is countable")]

ALT = ("Three boxes in a column, AC at the top, DC in the middle and CC at the bottom, with arrows down from AC to DC "
       "and from DC to CC. Beside AC: well-orders, Zorn's lemma, bases of each vector space. Beside DC: well-founded if "
       "and only if no descending sequence. Beside CC: a countable union of countable sets is countable.")


@figure("f3-cho-weak-forms", size=(FULL * 0.8, 2.3), alt=ALT)
def weak_forms(c):
    for i, (name, says) in enumerate(ROWS):
        yy = 1.8 - 0.9 * i
        c.rounded_rect(-0.4, yy - 0.22, 0.4, yy + 0.22, 0.1, color="ink", width=0.6, fill=tint("accent", 0.9))
        c.label((0, yy), rf"\mathsf{{{name}}}", pos="center", size="footnotesize")
        c.text((0.7, yy), says, pos="right", size="scriptsize")
        if i:
            c.arrow((0, yy + 0.9 - 0.24), (0, yy + 0.24), width=0.5)
