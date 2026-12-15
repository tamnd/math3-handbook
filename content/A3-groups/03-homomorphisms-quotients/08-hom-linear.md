---
title: The linear case
---

## Quotient spaces as quotient groups {#sec:hom-linear-link link=A2}

This section links the chapter to the quotients of A2, and the rest of the book does not depend on it. A2 builds the [[quotient-space|quotient space]] $V/W$ of a vector space by a subspace (@def:quo-quotient-space) and proves three isomorphism theorems for it. They are the theorems of this chapter for the additive group $(V, +)$, with the scalars kept along.

Forget the scalars. Then $W$ is a subgroup of the abelian group $(V, +)$, as @sec:cos-subspaces shows, and it is normal since $(V, +)$ is abelian. So $V/W$ is a quotient group, with the sum $(u + W) + (v + W) = (u + v) + W$ of @prop:hom-quotient-group. The scalars add one rule, $c(v + W) = cv + W$, and it is well defined because $W$ is closed under multiplication by scalars (@prop:quo-well-defined). A linear map $T : V \to U$ is a homomorphism of the additive groups, its kernel as a linear map is its kernel as a homomorphism, and the same holds for the images.

So each theorem of A2 is a theorem of this chapter, plus a check that the isomorphism respects scalars.

| This chapter | A2, Chapter 2 |
| --- | --- |
| @prop:hom-universal | @thm:quo-universal |
| @thm:hom-first-isomorphism | @thm:quo-first-isomorphism |
| @thm:hom-second-isomorphism | @thm:quo-second-isomorphism |
| @thm:hom-third-isomorphism | @thm:quo-third-isomorphism |
| @thm:hom-correspondence | @thm:quo-correspondence |

For example, the isomorphism $\bar\varphi$ of @thm:hom-first-isomorphism for a linear map $T$ sends $v + \ker T$ to $Tv$. It respects scalars, since $\bar\varphi(c(v + \ker T)) = T(cv) = c\,Tv$. This is the isomorphism of @thm:quo-first-isomorphism.

Two things change in the passage from vector spaces to groups. First, every subspace is normal, so A2 never needs the hypothesis of normality; for groups it is the whole difficulty. Second, a vector space splits as $V \cong W \oplus V/W$, but a group need not split in the same way. A2 warns about this in @pit:quo-groups-do-not-split. The group $\mathbb{Z}/4$ has the subgroup $\{0, 2\}$ of order 2 with quotient of order 2, but $\mathbb{Z}/4$ is cyclic, so it is not isomorphic to $\mathbb{Z}/2 \times \mathbb{Z}/2$. Chapter 7 studies when a group is built from a normal subgroup and a quotient.

::: check chk:hom-linear
1. Let $T : \mathbb{R}^3 \to \mathbb{R}$, $T(x, y, z) = x + y + z$. Describe the cosets of $\ker T$ and the group $\mathbb{R}^3/\ker T$.
2. In $(\mathbb{Z}/2)^3$, let $W$ be spanned by $(1, 1, 0)$. How many elements has $(\mathbb{Z}/2)^3/W$, and is it a vector space over $\mathbb{Z}/2$?
:::
