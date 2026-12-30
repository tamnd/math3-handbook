"""F10, Chapter 11, fig:eftp-connectives. The realizers of "and", "or" and "implies".

Take two sets of realizers, phi = {a1, a2} and psi = {b1, b2, b3}. A realizer of phi and psi is a pair p a b with a
in phi and b in psi. A realizer of phi or psi is a pair with the tag tt and a member of phi, or with the tag ff and a
member of psi. A realizer of phi implies psi is an element c that sends each member of phi to a member of psi; the
figure shows one such c by its values. The program builds the three sets and checks their sizes, and checks that the
chosen c sends phi into psi.
"""

from itertools import product

from mhb.figlib import FULL, figure

PHI = ["a_1", "a_2"]
PSI = ["b_1", "b_2", "b_3"]
AND = list(product(PHI, PSI))
OR = [("tt", a) for a in PHI] + [("ff", b) for b in PSI]
C = {"a_1": "b_2", "a_2": "b_2"}
assert len(AND) == len(PHI) * len(PSI) and len(OR) == len(PHI) + len(PSI)
assert all(C[a] in PSI for a in PHI)

ALT = ("Three panels. First, and: a grid with rows a1, a2 and columns b1, b2, b3, each cell a pair p a b. Second, "
       "or: two groups, the pairs with tag tt and a1 or a2, and the pairs with tag ff and b1, b2 or b3. Third, "
       "implies: a1 and a2 on the left, b1, b2, b3 on the right, and arrows from a1 and a2 to b2, the values of one "
       "realizer c.")


@figure("f10-eftp-connectives", size=(FULL * 0.95, 1.9), panels=3, share=False, ratios=(1.25, 1.0, 1.0), alt=ALT)
def connectives(a, b, c):
    a.view(-0.9, 3.2, -0.6, 2.6)
    for j, y in enumerate(PSI):
        a.label((0.5 + j, 2.25), y, pos="center", size="scriptsize")
    for i, x in enumerate(PHI):
        a.label((-0.45, 1.35 - i), x, pos="center", size="scriptsize")
        for j, y in enumerate(PSI):
            a.path([(j, 0.9 - i), (j + 1, 0.9 - i), (j + 1, 1.8 - i), (j, 1.8 - i)], closed=True, color="muted",
                   width=0.4)
            a.label((j + 0.5, 1.35 - i), f"\\mathsf{{p}}\\,{x}\\,{y}", pos="center", size="scriptsize")
    a.caption = "$\\phi \\wedge \\psi$"
    b.view(-0.2, 3.2, -0.6, 2.6)
    for i, (tag, x) in enumerate(OR):
        y = 2.2 - i * 0.55
        b.label((1.5, y), f"\\mathsf{{p}}\\,\\mathsf{{{tag}}}\\,{x}", pos="center", size="scriptsize",
                color="accent" if tag == "tt" else "ink")
    b.caption = "$\\phi \\vee \\psi$"
    c.view(-0.2, 3.2, -0.6, 2.6)
    lp = {x: (0.6, 1.7 - i * 1.0) for i, x in enumerate(PHI)}
    rp = {y: (2.5, 2.1 - i * 0.9) for i, y in enumerate(PSI)}
    for x, p in lp.items():
        c.point(p, r=1.6)
        c.label(p, x, pos="left", size="scriptsize")
        c.arrow(p, rp[C[x]], color="accent", width=0.5)
    for y, p in rp.items():
        c.point(p, r=1.6)
        c.label(p, y, pos="right", size="scriptsize")
    c.caption = "$\\phi \\Rightarrow \\psi$: one $c$"
