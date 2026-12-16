"""F3, Chapter 1, fig:zfc-separation. Separation cuts a part out of a given set; naive comprehension cuts a part out
of the class V of all sets, which has no boundary.

The program checks the left panel on a small set: the dots in the shaded part are exactly the elements of A that
satisfy the sample property (even numbers).
"""

from mhb.figlib import FULL, figure, tint

A = {1, 2, 3, 4, 5, 6}
PHI = {x for x in A if x % 2 == 0}
assert PHI <= A and PHI == {2, 4, 6}
POS = {1: (-1.1, 0.5), 2: (0.4, 0.55), 3: (-1.2, -0.45), 4: (0.9, -0.05), 5: (-0.5, 0.05), 6: (0.35, -0.5)}
assert all((x in PHI) == (POS[x][0] > 0) for x in A)   # the shaded part is the right half

ALT = ("Two panels. Left: a solid oval labelled A holds six dots; its right half is shaded and labelled the set of x "
       "in A with phi of x, and three dots lie in the shaded half. Right: a large dashed outline labelled V, the class "
       "of all sets, with no solid boundary; a dashed shaded blob inside is labelled the collection of x with phi of "
       "x, and a question mark says that it need not be a set.")


@figure("f3-zfc-separation", size=(FULL * 0.9, 1.9), panels=2, alt=ALT)
def separation(a, b):
    a.rounded_rect(-1.6, -0.9, 1.6, 0.9, 0.7, color="ink", width=0.8)
    a.rounded_rect(0.0, -0.88, 1.58, 0.88, 0.65, color=None, fill=tint("accent", 0.8))
    for x in A:
        a.point(POS[x], color="accent" if x in PHI else "ink")
    a.label((-1.6, 0.9), "A", pos="above left")
    a.label((1.2, 0.9), r"\{x \in A : \varphi(x)\}", pos="above", color="accent")
    a.caption = "separation"
    b.rounded_rect(-1.8, -0.95, 1.8, 0.95, 0.4, color="muted", width=0.6, dash="dashed")
    b.label((-1.8, 0.95), r"\mathbf{V}", pos="above left", color="muted")
    b.rounded_rect(-0.2, -0.85, 1.5, 0.4, 0.5, color="accent", width=0.6, dash="dashed", fill=tint("accent", 0.85))
    b.label((0.65, 0.4), r"\{x : \varphi(x)\}", pos="above", color="accent")
    b.text((0.65, -0.25), "a set?", color="accent")
    b.caption = "naive comprehension"
