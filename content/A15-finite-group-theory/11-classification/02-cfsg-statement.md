---
title: The statement
---

The theorem fits into one sentence with four parts. Each part needs a few words of explanation.

## Four families

::: theorem thm:cfsg-classification (The classification of the finite simple groups) {lean="none: the statement needs the families of Lie type, which Mathlib does not have"}
Every finite [[simple-group|simple group]] is isomorphic to a group of this list.

1. A cyclic group $\mathbb{Z}/p$ of prime order.
2. An [[alternating-group|alternating group]] $A_n$ with $n \ge 5$.
3. A simple [[group-of-lie-type|group of Lie type]]: a simple group of @thm:liet-table, or the Tits group of order 17971200.
4. One of the 26 groups in the table of @thm:cfsg-sporadic-table.

Conversely, all groups of the list are simple.
:::

*This theorem is not proved in this book.* The first proof is spread over many papers of many authors. Gorenstein's rough count gave about 15,000 journal pages [@solomon2001]. Section 11.5 describes the way. The theorem is called the **classification of the finite simple groups**. A **sporadic group** is one of the 26 groups in part 4. The word goes back to Burnside. In 1911 he wrote about the groups of Mathieu: "These apparently sporadic simple groups would probably repay a closer examination than they have yet received" [@burnside1911, Note N; @hiss2003].

@fig:cfsg-families shows the four parts with their sizes.

::: figure fig:cfsg-families {fig=a15-cfsg-families width=0.95}
A map of the statement. The 16 types of Lie type stand in three boxes: the classical types, the exceptional types of Chevalley, and the twisted exceptional types. The Tits group has its own small box, because it is a derived group and not a member of a family. The sporadic groups are counted in two boxes: 20 in the Monster and 6 pariahs, see Section 11.6.
:::

The second direction, that the groups of the list are simple, was known family by family before the first one. We have proofs in A3 for $A_n$, in Chapters 8 and 9 for the types $A_m$, ${}^2A_m$ and $C_m$, and in the next section for five sporadic groups. The first direction is the hard one: nothing is missing.

## Groups with two names

The theorem counts groups up to isomorphism. A few small groups have two places on the list. For the ranges of $m$ and $q$ in @thm:liet-table all coincidences are in this table [@wilson2009].

| order | names | where |
| --- | --- | --- |
| 60 | $A_5 \cong \mathrm{PSL}_2(4) \cong \mathrm{PSL}_2(5)$ | @thm:pslq-isomorphisms |
| 168 | $\mathrm{PSL}_2(7) \cong \mathrm{PSL}_3(2)$ | @thm:pslq-168 |
| 360 | $A_6 \cong \mathrm{PSL}_2(9) \cong \mathrm{PSp}_4(2)'$ | @thm:pslq-isomorphisms, Section 9.1 |
| 504 | $\mathrm{PSL}_2(8) \cong {}^2G_2(3)'$ | stated in Section 9.8 |
| 6048 | $\mathrm{PSU}_3(3) \cong G_2(2)'$ | stated in Section 9.8 |
| 20160 | $A_8 \cong \mathrm{PSL}_4(2)$ | @thm:liet-a8 |
| 25920 | $\mathrm{PSp}_4(3) \cong \mathrm{PSU}_4(2)$ | stated in Section 9.8 |

No group on the list is in two different parts of the list for another reason. In particular no sporadic group is alternating or of Lie type. This follows from the orders, as in @ex:cfsg-7920.

## The names of the ATLAS

Much of what is known about these groups is in a large book of tables, the ATLAS of finite groups [@conway1985]. It has short names, and papers on simple groups use them without explanation. We explain them here and use them only in this chapter.

| ATLAS | our name |
| --- | --- |
| $L_n(q)$ | $\mathrm{PSL}_n(q)$ |
| $U_n(q)$ | $\mathrm{PSU}_n(q)$, so the matrices have entries in $\mathbb{F}_{q^2}$ |
| $S_{2m}(q)$ | $\mathrm{PSp}_{2m}(q)$ |
| $O_n(q)$, $O_n^{+}(q)$, $O_n^{-}(q)$ | the simple group $\mathrm{P}\Omega_n(q)$ or $\mathrm{P}\Omega_n^{\pm}(q)$, not the orthogonal group |
| $n$ | a cyclic group of order $n$ |
| $p^k$ | an elementary abelian group of order $p^k$ |
| $p^{1+2k}_{+}$, $p^{1+2k}_{-}$ | the two extraspecial groups of order $p^{1+2k}$ |

Names are put together from left to right. Let $G$ have a normal subgroup isomorphic to $A$ with quotient isomorphic to $B$. The ATLAS writes $A.B$ for such a group. If it is known that $G$ is a semidirect product, the name is $A{:}B$. If it is known that $G$ is not a semidirect product of this kind, the name is $A{\cdot}B$. The name does not say how $B$ acts on $A$, so two groups can share a name.

::: example ex:cfsg-atlas (Reading names)
The name $2^3{:}L_3(2)$ means a semidirect product of $(\mathbb{Z}/2)^3$ with $\mathrm{PSL}_3(2) = \mathrm{GL}_3(2)$. With the usual action it is the affine group $\mathrm{AGL}_3(2)$ of order $8 \cdot 168 = 1344$. The ATLAS name of the second group with 72 elements in Section 6.1 is $3^2{:}Q_8$. It is a semidirect product of $(\mathbb{Z}/3)^2$ with a quaternion group, and in the next section it is the start of a construction.

The names $S_4 = 2^2{:}S_3$ and $S_6 = A_6{:}2$ hide the usual name of the group. There are two other groups of the form $A_6.2$ in $\operatorname{Aut}(A_6)$: $\mathrm{PGL}_2(9) = A_6{:}2$ and $M_{10} = A_6{\cdot}2$. In $M_{10}$ all elements of order 2 lie in $A_6$, see @ex:gfit-a6. So $M_{10}$ is no semidirect product with $A_6$. The first of these two groups and $S_6$ have the same name, and they are not isomorphic. Where it matters, the ATLAS puts a small index at the 2 to keep them apart.
:::

## What the words mean

*A list.* The list must be fixed before a proof can start. In the 1960s it was not fixed. In 1965 Janko found a simple group that nobody expected, and in the next ten years the list grew by twenty more groups [@solomon2001]. A new group was no error in the theory. It was a case that a proof had met, and that did not lead to a contradiction.

*A known group.* The proof is an induction. Suppose that the theorem is false, and let $G$ be a counterexample of the smallest order. So $G$ is simple and it is not on the list. Let $H$ be a proper subgroup of $G$, and let $K$ be a normal subgroup of $H$. If $H/K$ is simple, then it is on the list, because its order is smaller. Take all simple groups $H/K$, where $H$ is a subgroup of a group and $K$ is normal in $H$. If they are all on the list, the papers call the group *known*, or a *$\mathcal{K}$-group*. So all proper subgroups of $G$ are known. This word is a definition and not a statement about the knowledge of people. The proof may use every property of the groups on the list. Therefore it needs many facts on 26 special groups and on 16 types.

*Not a list of finite groups.* By the theorem of Jordan and Hölder in A3 each finite group is built from simple groups. The classification gives the material. It does not say in how many ways the material can be put together. Already the groups of order $2^n$, where each factor is $\mathbb{Z}/2$, are too many for a useful list.

::: check chk:cfsg-statement
1. Which of the groups $A_4$, $\mathrm{PSL}_2(3)$, $\mathrm{PSp}_4(2)$, $\mathrm{PSL}_4(2)$ and $\mathrm{Sz}(2)$ are simple?
2. Which order has a group with the name $2^4{:}A_8$? Give a group with this name.
3. Let $G$ be a counterexample of the smallest order to @thm:cfsg-classification. Can $G$ have a subgroup isomorphic to $S_{100}$?
:::
