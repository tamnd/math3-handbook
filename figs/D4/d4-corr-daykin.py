"""D4, Chapter 8, fig:corr-daykin. Two families of subsets of {1, 2, 3}, their joins and their meets.

A = {1, 12, 13} and B = {2, 12, 23}, where 12 stands for {1, 2}. Panel (a) marks A and B on the cube of the subsets,
panel (b) the family of joins A v B = {S | T} and the family of meets A ^ B = {S & T}. The method: the program
forms all 9 unions and all 9 intersections and checks that A v B = {12, 123}, A ^ B = {empty, 1, 2, 3, 12}, and
|A| |B| = 9 <= 10 = |A v B| |A ^ B|. A set in both families of a panel is drawn with both marks.
"""

from mhb.figlib import FULL, figure, style

POS = {(): (0, 0), (1,): (-1, 1), (2,): (0, 1), (3,): (1, 1), (1, 2): (-1, 2), (1, 3): (0, 2), (2, 3): (1, 2),
       (1, 2, 3): (0, 3)}
SETS = [frozenset(s) for s in POS]
AT = {frozenset(s): p for s, p in POS.items()}
EDGES = [(s, t) for s in SETS for t in SETS if s < t and len(t) == len(s) + 1]


def fam(*sets):
    return {frozenset(s) for s in sets}


A = fam([1], [1, 2], [1, 3])
B = fam([2], [1, 2], [2, 3])
JOIN = {s | t for s in A for t in B}
MEET = {s & t for s in A for t in B}
assert JOIN == fam([1, 2], [1, 2, 3])
assert MEET == fam([], [1], [2], [3], [1, 2])
assert len(A) * len(B) == 9 <= 10 == len(JOIN) * len(MEET)


def name(s):
    return r"\emptyset" if not s else "".join(str(i) for i in sorted(s))


ALT = ("Two copies of the diagram of the eight subsets of {1, 2, 3}. (a) Filled dots of one color mark 1, 12 and "
       "13, and rings of a second color mark 2, 12 and 23. (b) Filled dots of a third color mark 12 and 123, and "
       "rings of a fourth color mark the empty set, 1, 2, 3 and 12.")


def cube(c, fill, ring, fcol, rcol):
    for s, t in EDGES:
        c.segment(AT[s], AT[t], color="light", width=style.CTRL)
    for s in SETS:
        if s in ring:
            c.point(AT[s], color=rcol, hollow=True, r=4.2)
        c.point(AT[s], name(s), pos="right", color=fcol if s in fill else "muted", hollow=s not in fill, r=2.4,
                lcolor="ink", size="footnotesize")


@figure("d4-corr-daykin", size=(FULL, 2.2), panels=2, alt=ALT)
def daykin(a, b):
    cube(a, A, B, "series1", "series2")
    a.caption = r"$\mathcal{A}$ (dots) and $\mathcal{B}$ (rings)"
    cube(b, JOIN, MEET, "series3", "series4")
    b.caption = r"$\mathcal{A} \vee \mathcal{B}$ (dots) and $\mathcal{A} \wedge \mathcal{B}$ (rings)"
