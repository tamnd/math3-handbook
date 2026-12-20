---
title: Kan extensions
---

Let $H$ be a subgroup of a group $G$. Each $G$-set is an $H$-set when we forget the elements outside $H$. In the other direction, an $H$-set $X$ gives two $G$-sets: the induced $G$-set $G \times_H X$ and the coinduced $G$-set $\operatorname{Hom}_H(G, X)$. They are the left and the right adjoint of the restriction to $H$. In the language of functors, a $G$-set is a functor $\mathsf{B}G \to \mathsf{Set}$, and the restriction is the composition with the inclusion $\mathsf{B}H \to \mathsf{B}G$.

@fig:kan-induced shows the induced $G$-set for a subgroup of order $2$ in $S_3$.

::: figure fig:kan-induced {fig=f6-kan-induced width=0.95}
The induced $S_3$-set $G \times_H X$ for $H = \{e, s\}$ with $s = (1\,2)$, and $X = \{0, 1\}$ with $s$ acting as the swap. Left: the $12$ pairs $(g, x)$, with one column for each $g \in S_3$ and the columns of each left coset $g H$ side by side. A segment joins the two pairs $(g s, x)$ and $(g, s \cdot x)$ of one class. Right: the $6$ classes $[g, x]$ in $3$ blocks, one for each coset $g H$, and the action of $t = (1\,2\,3)$, which moves each block to the next one. The program finds $6$ classes of $2$ pairs each, so $|G \times_H X| = [G : H] \, |X| = 3 \cdot 2$. For the trivial action of $H$ on $X$ it finds $6$ classes in $2$ orbits.
:::

A Kan extension generalizes this construction. Let $K \colon \mathcal{C} \to \mathcal{D}$ and $F \colon \mathcal{C} \to \mathcal{E}$ be functors. The left Kan extension $\operatorname{Lan}_K F$ is a functor $\mathcal{D} \to \mathcal{E}$ with a transformation $F \Rightarrow (\operatorname{Lan}_K F) \circ K$, which is universal among all such pairs, and the right Kan extension $\operatorname{Ran}_K F$ is dual. Colimits, limits, adjoint functors and the Yoneda lemma are all instances, so Mac Lane wrote that all concepts are Kan extensions.

The chapter computes Kan extensions by a pointwise formula over comma categories. It writes each presheaf as a colimit of representable presheaves, and it extends functors along the Yoneda embedding, which gives the nerve and the geometric realization. Coends give the formula one more form.

A Go package `kan` computes comma categories, Kan extensions of functors to finite sets and induced $G$-sets, and checks the universal properties.

## Goals

After this chapter you can:

- build the induced and the coinduced $G$-set of an $H$-set, and count their elements;
- define left and right Kan extensions, and show that they are adjoint to the restriction along a functor;
- compute a Kan extension by the pointwise formula over a comma category;
- show that adjoint functors, colimits, limits and representable functors are Kan extensions;
- write a presheaf as a colimit of representables, and extend a functor along the Yoneda embedding;
- define ends and coends, and write natural transformations as an end;
- compute Kan extensions of functors between finite categories with a program.

## Prerequisites

The chapter uses [[group-action|group actions]] and [[coset|cosets]] from A3 (@def:act-action, @def:cos-left-coset, @def:cos-index), and actions as functors (@prop:fnt-actions). It uses [[functor-category|functor categories]] and whiskering (@def:fnt-functor-category, @def:fnt-horizontal), and [[categorical-colimit|colimits]] and limits (@def:lim-limit, @prop:lim-set, @thm:lim-pointwise). It uses [[adjunction|adjunctions]] with universal arrows (@def:adj-adjunction, @thm:adj-universal-arrows). It also uses [[comma-category|comma categories]] (@def:aft-comma), the [[yoneda-lemma|Yoneda lemma]] (@thm:yon-lemma) and the [[category-of-elements|category of elements]] (@def:yon-elements).
