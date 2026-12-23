---
title: From hyperbolic groups to 3-manifolds
---

How large is the class of groups that are virtually subgroups of a right-angled Artin group? In this section we state theorems without proof (@fig:spcc-chain). Together they answer questions on $3$-manifolds that had been open for decades. A closed manifold is compact without boundary, and it is *hyperbolic* if it is a quotient $\mathbb{H}^3/G$ by a group $G$ of isometries that acts freely and properly. Then $G = \pi_1(M)$ acts geometrically on $\mathbb{H}^3$ (@cor:qiso-universal-cover). Each triangle of $\mathbb{H}^3$ lies in a plane $\mathbb{H}^2$, so its triangles are as slim as those of $\mathbb{H}^2$, and $G$ is a hyperbolic group.

::: figure fig:spcc-chain {fig=g17-spcc-chain width=1.0}
The chain of theorems of this section. Each box is a property of the group or of the manifold, and each arrow is a theorem.
:::

*Step 1: surfaces.* Let $M$ be a closed hyperbolic $3$-manifold. Kahn and Markovic showed that there are a closed hyperbolic surface $S$ and a continuous map $S \to M$ that is injective on fundamental groups [@kahnmarkovic2012, Theorem 1.2]. Their surfaces are nearly flat: the group of $S$ acts on $\mathbb{H}^3$ almost as on a plane [@kahnmarkovic2012, Theorem 1.1].

*Step 2: cubes.* Each such surface group cuts $\mathbb{H}^3$ into two large parts, along a surface near a plane. Bergeron and Wise use that these cuts separate any two points at infinity, and they put the cuts into Sageev's construction from Section 11.3.

::: theorem thm:spcc-cubulation (Bergeron and Wise)
The fundamental group of a closed hyperbolic $3$-manifold acts freely and cocompactly on a CAT(0) cube complex.
:::

This is [@bergeronwise2012, Theorem 5.3].

*Step 3: special covers.* The next theorem is due to Agol [@agol2013, Theorem 1.1]. Its proof uses results of Wise on hyperbolic groups that are built from smaller ones along quasiconvex subgroups [@wise2021].

::: theorem thm:spcc-agol (Agol)
Let $G$ be a hyperbolic group that acts properly and cocompactly on a CAT(0) cube complex $X$. Then $G$ has a subgroup $F$ of finite index that acts freely on $X$, and $X/F$ is a special cube complex.
:::

*Step 4: consequences.* Let $Y$ be a compact special cube complex. If $\pi_1(Y) \neq 1$, there is a homomorphism of $\pi_1(Y)$ onto $\mathbb{Z}$ [@haglundwise2008, Theorem 1.5]. If $\pi_1(Y)$ is hyperbolic, each quasiconvex subgroup of it is separable [@haglundwise2008, Theorem 1.3].

::: corollary cor:spcc-betti (Virtual first Betti number)
Each closed hyperbolic $3$-manifold $M$ has a finite cover $M'$ whose first Betti number is positive.
:::

::: proof
The group $G = \pi_1(M)$ is hyperbolic and infinite. By @thm:spcc-cubulation and @thm:spcc-agol there is a subgroup $F$ of finite index that is the fundamental group of a compact special cube complex. It is infinite, so it has a homomorphism onto $\mathbb{Z}$. Let $M' = \mathbb{H}^3/F$. This is a finite cover of $M$, and $H_1(M'; \mathbb{Z})$ is the abelianization of $F$. So it has a quotient $\mathbb{Z}$.
:::

Agol obtained more. Each closed aspherical $3$-manifold has a finite cover that contains an embedded closed surface of positive genus with an injective fundamental group [@agol2013, Theorem 9.1]. Each closed hyperbolic $3$-manifold has a finite cover that is a bundle of surfaces over a circle, and all finitely generated subgroups of its group are separable [@agol2013, Theorem 9.2].

## The hypotheses

*Hyperbolic.* @thm:spcc-agol fails without this word. There are simple groups that act properly and cocompactly on a product of trees, as Agol remarks after his theorem. Such a group can be infinite. A simple infinite group has no subgroup of finite index except itself, and it is not residually finite. So by @cor:spcc-separable it is not a subgroup of any $A_\Gamma$.

*Cubes.* Not each hyperbolic group is known to be residually finite. Section 4.8 reports on two texts from 2026 that claim a counterexample, which we have not checked. By @thm:spcc-agol such a group acts properly and cocompactly on no CAT(0) cube complex. Otherwise it has a residually finite subgroup $F$ of finite index. The subgroups of finite index in $F$ also have finite index in $G$, and their intersection is $1$, so $G$ is residually finite.

::: check chk:spcc-agol
1. Which of the four steps uses that $M$ has dimension $3$?
2. Let $G$ be hyperbolic, and let it act properly and cocompactly on a CAT(0) cube complex. Why is $G$ residually finite?
:::
