"""D9, Chapter 5, fig:tlrn-dnf. The DNF (x_1 and x_2 and x_3) or (not x_1 and x_2 and x_4) or (x_4 and x_5 and
not x_6) as a formula tree, at the point where x_5 is false and every other x_i is true.

The program evaluates the terms and the formula at the point, and finds the pivotal variables by flipping each one.
It checks: only the first term is true; the pivotal variables are x_2 and x_3; flipping x_1 makes the second term
true; x_4 is not pivotal.
"""

from mhb.figlib import figure, style

TERMS = [[(1, True), (2, True), (3, True)], [(1, False), (2, True), (4, True)], [(4, True), (5, True), (6, False)]]
PT = {i: i != 5 for i in range(1, 7)}


def lit(a, i, pos):
    return a[i] if pos else not a[i]


def term(a, t):
    return all(lit(a, i, p) for i, p in t)


def dnf(a):
    return any(term(a, t) for t in TERMS)


TRUE = [k for k, t in enumerate(TERMS) if term(PT, t)]
assert TRUE == [0] and dnf(PT)


def flip(a, i):
    b = dict(a)
    b[i] = not b[i]
    return b


PIV = [i for i in range(1, 7) if dnf(flip(PT, i)) != dnf(PT)]
assert PIV == [2, 3]
assert term(flip(PT, 1), TERMS[1])

DX = 0.42
LEAF = [((3 * k + j - 4) * DX + (k - 1) * 0.25, 0.0) for k in range(3) for j in range(3)]
AND = [(LEAF[3 * k + 1][0], 0.95) for k in range(3)]
TOP = (0.0, 1.8)

ALT = ("A tree drawn upside down. At the top is a node OR, joined to three nodes AND. Each AND node is joined to "
       "three literals below it: x1, x2, x3 under the first; not x1, x2, x4 under the second; x4, x5, not x6 under "
       "the third. Filled dots are true literals and hollow dots false ones. The first AND node and the OR node are "
       "filled, and the lines that join them and the first three literals are thick. The literals x2 and x3 under "
       "the first AND node have a ring, since they are pivotal. The second and third AND nodes are hollow.")


@figure("d9-tlrn-dnf", size=(4.0, 2.0), alt=ALT)
def dnf_fig(c):
    for k, t in enumerate(TERMS):
        hot = k in TRUE
        w = 1.6 if hot else style.CTRL
        col = "accent" if hot else "muted"
        c.segment(AND[k], TOP, color=col, width=w)
        for j, (i, pos) in enumerate(t):
            p = LEAF[3 * k + j]
            c.segment(p, AND[k], color=col, width=w)
            if hot and i in PIV:
                c.circle(p, 0.1, color="accent", width=style.VECTOR)
            c.point(p, color="ink", hollow=not lit(PT, i, pos), r=2.6)
            c.label(p, (rf"x_{i}" if pos else rf"\neg x_{i}"), pos="below", gap=7, size="footnotesize")
        c.point(AND[k], color="ink", hollow=not hot, r=3.0)
        c.text((AND[k][0] + 0.1, AND[k][1]), "AND", pos="right", size="footnotesize")
    c.point(TOP, color="ink", hollow=not dnf(PT), r=3.4)
    c.text((TOP[0] + 0.12, TOP[1]), "OR", pos="right")
