---
title: Notes
---

## History

Frobenius wrote the first character tables in his paper of 1896 [@frobenius1896b]. He found the characters from the class constants $a_{ijk}$, as in @thm:ctab-class-constants read backward, and gave the tables of the rotation groups of the tetrahedron, the octahedron and the icosahedron. In effect he solved the equations $\omega(z_i)\omega(z_j) = \sum_k a_{ijk}\omega(z_k)$, which is the method of @sec:ctab-dixon. Burnside made the method a standard tool in the second edition of his book [@burnside1911], with the class matrices of @sec:ctab-dixon and many tables of small groups. Dixon turned it into a program in 1967 [@dixon1967]. He worked modulo a prime to avoid errors of rounding, and he recovered the complex values from the values modulo $p$, as in @alg:ctab-dixon. Schneider later made the method faster with a better choice of the class matrices, and computer algebra systems still use the method of Burnside and Dixon.

The tables of larger groups need more theory, much of it in Chapters 5 to 7. The Atlas of finite groups, published by Conway, Curtis, Norton, Parker and Wilson in 1985, gives the tables of the sporadic simple groups and of many other simple groups. It prints the power maps of @sec:ctab-limits next to each table, since the rows do not determine them.

## Where it goes

Chapter 5 builds new characters by induction from subgroups, and this gives most rows of the tables of larger groups. Chapter 7 proves that $\chi(1)$ divides $|G|$, the fact that @alg:ctab-check tests, and uses the class constants of @sec:ctab-class-algebra to prove Burnside's theorem on groups of order $p^aq^b$. Chapter 8 finds the table of $S_n$, whose columns are the cycle types. The kernels of @sec:ctab-kernels return in the finite group theory of A15, for example in Frobenius's theorem on the kernel. Within this book, the table reads off the facts of A3: the class equation (A3, @thm:act-class-equation), the simplicity of $A_5$ (A3, @thm:alt-a5-simple), the abelian group $G/G'$ (A3, @thm:fab-structure), and solvability (A3, @prop:solv-composition).

In Mathlib [@mathlib2026], the conjugacy classes are `ConjClasses G`, and @prop:ctab-commuting-pairs is `card_comm_eq_card_conjClasses_mul_card`, used in @exr:ctab-lean-commuting. The class equation, whose terms the columns give in @sec:ctab-columns, is `Group.nat_card_center_add_sum_card_noncenter_eq_card`. The group $A_5$ is `alternatingGroup (Fin 5)`, and its simplicity is `alternatingGroup.isSimpleGroup_five`. The table of @thm:ctab-a5 is not in Mathlib, and neither are @thm:ctab-column-orthogonality, @thm:ctab-normal-subgroups and @thm:ctab-class-constants.

## Other books

[@serre1977, Chapter 5] gives the tables of the cyclic and dihedral groups, of $A_4$ and $S_4$, and of the group of the cube in a short form. [@fultonharris1991, Lectures 2 and 3] finds the tables of $S_4$, $A_4$, $S_5$ and $A_5$ with many pictures and with the symmetric and exterior squares. [@jamesliebeck2001, Chapters 16 to 18 and 25 to 27] has the most worked tables, among them those of the groups of order $pq$, of some $p$-groups and of the simple group of order $168$. Its Chapter 17 reads the normal subgroups and the lifts from the table. [@isaacs1976, Chapters 2 and 3] proves the results of @sec:ctab-kernels and @sec:ctab-class-algebra for every finite group, with the class constants and the integrality of Chapter 7.
