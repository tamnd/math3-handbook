---
title: Which of these are the same?
---

Look at the four tables of @fig:sipr-tables. Each one is the table of a group with four elements, and each one uses its own names. How many different groups do they show?

The question has two answers. As sets with operations, the four tables are four different objects: their elements have different names, and even $T_3$ and $T_4$, which look alike, have different elements. Up to renaming there are two groups. The renaming $0 \mapsto 1$, $1 \mapsto i$, $2 \mapsto -1$, $3 \mapsto -i$ carries the table $T_1$ to the table $T_2$, and the renaming $1 \mapsto e$, $3 \mapsto a$, $5 \mapsto b$, $7 \mapsto c$ carries $T_3$ to $T_4$. No renaming carries $T_1$ to $T_3$. In $T_1$ the element $1$ needs four steps to come back to $0$, while in $T_3$ each element squared is the unit $1$. A renaming that respects the tables keeps this difference (@prop:grp-isomorphism-invariants).

A mathematician gives the second answer without a pause. She says "the cyclic group of order $4$" and "the Klein four-group", as if each were one object. Then she proves a fact for one table and uses it for all tables of the same kind. Set theory gives no rule for this step. It only says that an isomorphism carries each property that the proof checks, and the proof must check this again for each property.

Univalent mathematics turns the habit into a theorem. A group is an element of the type $\mathrm{Group}_{\mathcal{U}_i}$ of @ex:ntyp-groups. A path between two groups in this type is the same as an isomorphism of groups (@cor:sipr-groups). So the type of groups with four elements has exactly two parts up to paths, and a property of groups moves along each path by transport. The renamings are not lost. There are two paths from $T_1$ to $T_2$, one for each renaming, and six paths from $T_3$ to $T_4$. @sec:sipr-algebra counts them.

The chapter proves this in four steps. @sec:sipr-precategories defines precategories and their isomorphisms. @sec:sipr-univalent asks that paths of objects be isomorphisms, and proves this for sets. @sec:sipr-principle lifts it from sets to sets with structure. @sec:sipr-algebra applies the result to groups, orders and spaces. The last three sections study functors, equivalences and the completion of a precategory.

::: check chk:sipr-opening

1. Find the inverse of $i$ in $T_2$, and the inverse of $3$ in $T_3$.
2. Which element of $T_1$ goes to $-i$ under the renaming of the text? Is there a second renaming from $T_1$ to $T_2$ that respects the tables?
3. The tables $T_3$ and $T_4$ show the same pattern of colors. Are they the same element of a set of tables?
:::
