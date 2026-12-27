---
title: Tannaka reconstruction for finite groups
---

Someone has a finite group and does not show it to you. You get only its representations: the vector spaces, the linear maps between them that commute with the group, and the tensor products. The matrices of the group elements are not in the list. Can you find the group?

::: figure fig:tnfg-family {fig=f14-tnfg-family width=0.95}
One element acts on all representations at once. Here a rotation $c$ and a reflection $t$ of the triangle act on the trivial representation $K$, on the sign $L$ and on the plane $V$ of $S_3$.
:::

An element $g$ of the group acts on each representation $V$ by a linear map $\theta_V$. These maps commute with all the maps between representations, the map on $V \otimes W$ is $\theta_V \otimes \theta_W$, and the map on the trivial representation $K$ is the identity. Does each family $\theta$ with these three properties come from one element of the group?

For a finite group the answer is yes, over each field, and the proof is short. It is the first case of *Tannaka reconstruction*. Then we ask which categories are the representations of a group or of a Hopf algebra, and what happens if the spaces behind the representations are not given.

## Goals

After this chapter you can:

- compute all natural families $\theta_V \colon V \to V$ from the regular representation;
- prove that the families that respect $\otimes$ are the elements of the group;
- translate between homomorphisms of groups and functors of their representations, and find the normal subgroups in the category;
- recognize the categories of modules of finite-dimensional Hopf algebras;
- decide with the algebra of functions if two fibre functors are isomorphic, and give an example where they are not.

## Prerequisites

From this volume you need monoidal functors and their transformations (@def:mnct-monoidal-transformation), Hopf algebras and group-like elements (@def:hpfm-grouplike), duals (@def:rgpv-dual), projective generators (@lem:rgpv-generator) and modules over Hopf algebras (@thm:rphf-bialgebra). From A8 you need modules over the group algebra (@thm:rgal-modules) and the regular representation (@def:rgal-regular). The last section is for readers of G12.
