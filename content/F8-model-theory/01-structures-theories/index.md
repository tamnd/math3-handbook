---
title: Structures, theories and elementary maps
---

The even integers with their order look like the integers with their order. If we divide each even number by 2, the first order becomes the second. So the same sentences are true in both. But put the even integers back among all integers, as in @fig:mstr-opening. The numbers 0 and 2 are neighbors in the upper row, and the point 1 lies between them in the lower row.

::: figure fig:mstr-opening {fig=f8-mstr-opening width=0.95}
The order of the even integers above the order of all integers, between $-4$ and $6$. The dashed lines join each even number to itself. In the upper row no point lies between 0 and 2, and in the lower row the point 1 does. Both rows go on without end to the left and to the right, which the picture leaves out.
:::

So the inclusion of the even integers in the integers does not keep the truth of all formulas about its points. Two structures can agree about all sentences, and one can lie inside the other, and still the elements of the small one change their properties in the large one. This chapter studies the maps that change nothing. They are the elementary maps of F2, and we now use them to build models of each size, to compare models, and to add new elements to a model.

Section 1.1 treats the two orders of the picture and asks the three questions that lead the volume. Sections 1.2 and 1.3 put names for elements into the language, and turn a structure into a list of sentences. With this list, Section 1.4 extends maps, and Section 1.5 builds a structure as the union of a chain. Section 1.6 finds a model of each size, and Section 1.7 counts the models of one size. Section 1.8 asks which elements a set determines. Section 1.9 makes new elements out of definable sets.

## Goals

After this chapter you can:

- decide in examples if an inclusion of structures is elementary, and give a formula that shows the contrary;
- add names for elements to a language, and take them away again;
- turn an extension problem into a set of sentences, and solve it with compactness;
- extend a partial elementary map to an elementary embedding of the whole structure;
- build an elementary substructure or an elementary extension of a given size;
- prove with Vaught's test that a theory is complete;
- count the models of a given size for sets, vector spaces, dense orders and algebraically closed fields;
- compute the definable closure and the algebraic closure of a set in simple structures;
- work with the classes of a definable equivalence relation as elements, and test if a real tuple can take the place of a class.

## Prerequisites

From F2 you need languages, structures and truth (@def:fol-structure, @def:fol-satisfaction), and [[compactness-theorem|compactness]] (@thm:lsk-compactness). You also need [[elementary-substructure|elementary substructures]] with the test of Tarski and Vaught (@def:lsk-elementary-substructure, @thm:lsk-tarski-vaught). [[definable-set|Definable sets]] are in @def:dfn-definable, and [[complete-theory|complete theories]] in @def:dfn-complete-theory. From F3 you need sums and products of infinite cardinals (@thm:crd-hessenberg). The examples use bases of vector spaces (@thm:fld-basis-exists) and the [[transcendence-degree|transcendence degree]] of a field (@thm:aclo-degree-invariant).
