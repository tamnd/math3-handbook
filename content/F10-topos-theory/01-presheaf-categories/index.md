---
title: Presheaf categories as universes of varying sets
---

A set of mathematics does not change. Many things that mathematics studies do change. Examples are the members of a club, the solutions of an equation over a growing ring, and a graph. @fig:pshf-opening shows a book of names on two days. Asked on the first day, the question "is this name a member?" has three answers and not two: now, tomorrow and never.

::: figure fig:pshf-opening {fig=f10-pshf-opening width=0.8}
The book of names today and tomorrow. Each arrow takes a name of today to its entry of tomorrow, and the arrows from Ann and Bo meet. The members are in color. On the left stands the answer to "is this name a member?", asked today.
:::

This chapter takes such varying sets seriously. They are the presheaves on a small category, and they form a world in which almost all of set theory can be done. There are products, subsets, sets of functions and sets of subsets, and one object $\Omega$ of truth values. What changes is the logic: it is intuitionistic, and it is classical only when each change can be undone.

## Goals

After this chapter you can:

- read a presheaf as a set that varies over stages, and draw the representable presheaves of a small category;
- compute limits, images and subpresheaves stage by stage, and test whether a map of presheaves is a mono or an epi;
- list the sieves of a finite category, and compute $\Omega$ and the classifying map of a subpresheaf;
- compute an exponential and a power object of small presheaves;
- evaluate an implication and a negation by stages, and prove that the logic is classical exactly for groupoids;
- describe a slice of presheaves as presheaves on a category of elements, and compute the three functors of a change of stages.

## Prerequisites

From F6 you need presheaves and the Yoneda lemma (@thm:yon-lemma), and the category of elements (@def:yon-elements). You also need limits in functor categories (@thm:lim-pointwise), adjunctions (@def:adj-adjunction) and the exponential of presheaves (@thm:mcc-presheaf-ccc). Kan extensions (@thm:kan-adjoint) appear in one remark only. From F2 you need Boolean algebras (@def:bool-algebra), and from A3 group actions (@def:act-action).
