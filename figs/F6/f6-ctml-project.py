"""F6, Chapter 13, fig:ctml-project. The Galois connection between Fin 4 and Fin 8.

(a) The chains Fin 4 and Fin 8, with dbl sending i to 2i and half sending j to ⌊j/2⌋. (b) The counit 2⌊j/2⌋ ≤ j on
Fin 8: an identity for the 4 even j and a strict inequality for the 4 odd j. The program checks that 2i ≤ j exactly
when i ≤ ⌊j/2⌋ for all 32 pairs, that the categories have 10 and 36 morphisms, and that the unit is an identity.
"""

from mhb.figlib import FULL, figure

from _f6 import poset_morphisms

A, B = range(4), range(8)
dbl = {i: 2 * i for i in A}
half = {j: j // 2 for j in B}
assert all((dbl[i] <= j) == (i <= half[j]) for i in A for j in B) and len(A) * len(B) == 32
assert len(poset_morphisms(A, int.__le__)) == 10 and len(poset_morphisms(B, int.__le__)) == 36
assert all(half[dbl[i]] == i for i in A)                           # the unit is an identity
counit = {j: dbl[half[j]] for j in B}
assert all(counit[j] <= j for j in B)
assert [j for j in B if counit[j] == j] == [0, 2, 4, 6] and [j for j in B if counit[j] < j] == [1, 3, 5, 7]

ALT = ("Left: three columns of dots, Fin 4, Fin 8 and Fin 4 again, with arrows dbl from i in the first column to 2 i "
       "in the middle and arrows half from j in the middle to the floor of j over 2 in the last column. Right: the 8 dots of Fin 8 on a line, "
       "with an arrow from j minus 1 to j above each odd j and a ring around each even j.")

DY = 0.32


@figure("f6-ctml-project", size=(FULL, 2.4), panels=2, alt=ALT)
def project(a, b):
    for x, name in ((0.0, "Fin 4"), (4.0, "Fin 4")):
        for i in A:
            a.point((x, DY * 2 * i), color="ink")
            a.label((x, DY * 2 * i), str(i), pos="left" if x == 0 else "right", size="scriptsize")
        a.text((x, -0.45), r"\texttt{" + name + "}", size="scriptsize")
    for j in B:
        a.point((2.0, DY * j), color="ink")
        a.label((2.0, DY * j), str(j), pos="above", size="scriptsize")
    a.text((2.0, -0.45), r"\texttt{Fin 8}", size="scriptsize")
    for i in A:
        a.arrow((0.08, DY * 2 * i), (1.92, DY * dbl[i]), color="series1")
    for j in B:
        a.arrow((2.08, DY * j), (3.92, DY * 2 * half[j]), color="series2")
    a.label((1.0, DY * 7.8), r"\mathtt{dbl}", color="series1", size="scriptsize")
    a.label((3.0, DY * 7.8), r"\mathtt{half}", color="series2", size="scriptsize")
    a.caption = r"$2i \le j \iff i \le \lfloor j/2 \rfloor$"
    for j in B:
        b.point((0.5 * j, 0.0), color="ink")
        b.label((0.5 * j, -0.1), str(j), pos="below", size="scriptsize")
        if counit[j] == j:
            b.point((0.5 * j, 0.0), color="series3", hollow=True, r=4.0)
        else:
            b.path([(0.5 * counit[j], 0.08), (0.5 * (counit[j] + j) / 2, 0.35), (0.5 * j, 0.08)],
                   color="series4", smooth=True, arrow="->")
    b.caption = r"the counit $2 \lfloor j/2 \rfloor \le j$"
