---
title: "Ordered groups and Hölder's theorem"
---

The group $\mathbb{Z} \times \mathbb{Z}$ with the order of a dictionary is a group with a total order that addition keeps. It does not sit inside $\mathbb{R}$ in a way that keeps the order, and @fig:ogh-opening shows why. This chapter studies groups with an order that both multiplications keep. It proves that the lattice of a lattice-ordered group is distributive. Its center is Hölder's theorem. Suppose that no positive element of an ordered group is infinitely small with respect to another. Then the group is abelian, and it is a subgroup of $(\mathbb{R}, +)$ up to an isomorphism that keeps the order. The chapter then treats convex subgroups, the abelian groups that have an order, and Archimedean ordered fields.

::: figure fig:ogh-opening {fig=a14-ogh-opening width=0.85}
Left: the group $\mathbb{Z} \times \mathbb{Z}$, with the points $(0, n)$, $n \ge 1$, in color. Right: in the lexicographic order they all lie below $(1, 0)$. So no embedding into $\mathbb{R}$ keeps the order.
:::

## Goals

After this chapter you can:

- describe the partial orders of a group that both multiplications keep by their positive cones;
- prove the identities of lattice-ordered groups, their distributivity, and the absence of elements of finite order other than $1$;
- prove Hölder's theorem, compute its embedding into $\mathbb{R}$, and prove that the embedding is unique up to a positive factor;
- find the convex subgroups and the Archimedean classes of an ordered group, and order a quotient by a convex normal subgroup;
- order each abelian group with no elements of finite order other than $0$ through a basis of a vector space over $\mathbb{Q}$;
- embed each Archimedean ordered field into $\mathbb{R}$, and show that $\mathbb{R}(x)$ is not Archimedean.

## Prerequisites

From A3 you need [[group|groups]], [[subgroup|subgroups]], [[normal-subgroup|normal subgroups]], [[quotient-group|quotient groups]] and [[cyclic-group|cyclic groups]] (@def:cos-cyclic, @thm:cos-subgroups-of-z). From F1 you need [[partial-order|partial orders]] and [[total-order|total orders]]. From N1 you need the [[complete-ordered-field|completeness of ℝ]] (@def:reals-complete-field), the [[archimedean-property|Archimedean property]] (@thm:reals-archimedean) and [[ordered-field|ordered fields]] (@def:reals-ordered-field). Section 7 uses a basis of a vector space (@thm:fld-basis-exists) and the well-ordering theorem (@thm:cho-well-ordering). From Chapter 2 you need distributive lattices (@def:mdi-distributive) and the cancellation criterion (@prop:mdi-cancellation).
