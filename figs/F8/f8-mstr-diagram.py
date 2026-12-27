"""F8, Chapter 1, fig:mstr-diagram. The table of the group with three elements beside the twelve sentences.

The program computes the table, writes the nine equations from it, and checks that the twelve sentences decide every
equation between two terms: the equations reduce each term with at most four constants to one constant, and the
inequalities keep the three constants apart.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

G = (0, 1, 2)
TABLE = {(a, b): (a + b) % 3 for a in G for b in G}
UNEQUAL = list(combinations(G, 2))
assert len(TABLE) == 9 and len(UNEQUAL) == 3
assert all(TABLE[TABLE[a, b], d] == TABLE[a, TABLE[b, d]] for a in G for b in G for d in G)

TERMS = {1: [(a, a) for a in G]}     # pairs (term, value in the group); a term is a constant or a pair of terms
for n in range(2, 5):
    TERMS[n] = [((s, t), (u + v) % 3) for k in range(1, n) for s, u in TERMS[k] for t, v in TERMS[n - k]]


def reduce(t):
    """The constant that the nine equations give for a term."""
    return t if isinstance(t, int) else TABLE[reduce(t[0]), reduce(t[1])]


assert all(reduce(t) == v for ts in TERMS.values() for t, v in ts)
assert reduce(((1, 1), 2)) == 1       # the example of the text

ALT = ("Left: the addition table of the numbers 0, 1, 2 modulo 3, with the rows 0 1 2, then 1 2 0, then 2 0 1. "
       "Right: nine equations in three columns, one for each field of the table, such as c_1 + c_2 = c_0, and below "
       "them the three inequalities between c_0, c_1 and c_2.")


@figure("f8-mstr-diagram", size=(FULL * 0.95, 1.9), alt=ALT)
def diagram(c):
    s = 0.62
    for i in range(3):
        for j in range(3):
            c.label((s * (j + 1.5), -s * (i + 1.5)), str(TABLE[i, j]), pos="center", size="small")
    c.polygon([(s, -s), (4 * s, -s), (4 * s, -4 * s), (s, -4 * s)], color="none", width=0)
    c.label((0.5 * s, -0.5 * s), "+", pos="center", size="small", color="accent")
    for i in range(3):
        c.label((s * (i + 1.5), -0.5 * s), str(i), pos="center", size="small", color="accent")
        c.label((0.5 * s, -s * (i + 1.5)), str(i), pos="center", size="small", color="accent")
    for k in range(5):
        w = 0.9 if k == 1 else 0.5
        c.segment((0, -k * s), (4 * s, -k * s), color="ink", width=w)
        c.segment((k * s, 0), (k * s, -4 * s), color="ink", width=w)
    x0, dx, dy = 3.75, 1.72, 0.55
    c.rounded_rect(x0 - 0.9, -4 * s, x0 + 2 * dx + 0.9, 0, 0.12, color="muted", width=0.6, fill=tint("accent", 0.94))
    for i in range(3):
        for j in range(3):
            c.label((x0 + i * dx, -0.38 - dy * j), f"c_{i} + c_{j} = c_{TABLE[i, j]}", pos="center",
                    size="footnotesize")
    for k, (a, b) in enumerate(UNEQUAL):
        c.label((x0 + k * dx, -0.42 - 3 * dy - 0.06), rf"c_{a} \neq c_{b}", pos="center", size="footnotesize",
                color="accent")
