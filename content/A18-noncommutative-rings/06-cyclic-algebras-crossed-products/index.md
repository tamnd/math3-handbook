---
title: "Division algebras: cyclic algebras and crossed products"
---

Over $\mathbb{R}$ there are only three division algebras of finite dimension: $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$. Over $\mathbb{Q}$ there are many more, and this chapter builds them. We start with a field $K$ and a finite group $G$ of automorphisms of $K$. The crossed product has a basis $u_\sigma$ over $K$, one for each $\sigma \in G$, with $u_\sigma a = \sigma(a) u_\sigma$. It is a central simple algebra over the fixed field $F$. When $G$ is cyclic, it is a cyclic algebra $(K/F, \sigma, b)$, and a test with norms from $K$ can show that it is a division algebra. With this test we find a division algebra of dimension $9$ over $\mathbb{Q}$. Twisted Laurent series then give division algebras of every degree. @fig:divr-opening shows the algebra of dimension $9$.

::: figure fig:divr-opening {fig=a18-divr-opening width=0.9}
The nine basis elements $\theta^i u^j$ of the algebra $A = (K/\mathbb{Q}, \sigma, 2)$ of @sec:divr-opening, with $\theta^3 = 1 + 2\theta - \theta^2$, $u \theta = (\theta^2 - 2) u$ and $u^3 = 2$. A column holds one power of $u$, and its three elements span the space $K u^j$. We prove in @sec:divr-degree-three that every nonzero element of $A$ has an inverse.
:::

## Goals

After this chapter you can:

- prove that a finite group $G$ of automorphisms of a field $K$ has $[K : K^G] = \lvert G \rvert$, and compute norms over the fixed field;
- build the crossed product of $K$ and $G$ from a factor set, and prove that it is a central simple algebra of dimension $\lvert G \rvert^2$;
- decide with norms when a cyclic algebra is a matrix algebra, and show with norms that it is a division algebra;
- prove with $2$-adic values that a cyclic algebra of degree $3$ over $\mathbb{Q}$ is a division algebra;
- build division algebras of every degree from twisted Laurent series.

## Prerequisites

From A6 you need [[central-simple-algebra|central simple algebras]] (@def:csa-central-simple), the [[skolem-noether-theorem|Skolem-Noether theorem]] (@thm:csa-skolem-noether), maximal subfields and their [[centralizer-of-subalgebra|centralizers]] (@prop:csa-maximal-subfield). You also need [[quaternion-algebra|quaternion algebras]] (@def:csa-quaternion-algebra, @lem:csa-quaternion-maps, @prop:csa-quaternion-simple), [[wedderburn-little-theorem|Wedderburn's little theorem]] (@thm:csa-little-wedderburn) and Wedderburn's theorem on simple Artinian rings (@thm:artw-wedderburn). From A2 you need the tower law for the [[extension-degree|degree]] (@thm:fld-tower). From A1 you need [[linear-independence|linear independence]], homogeneous systems (@cor:more-unknowns) and the product rule for [[determinant|determinants]] (@thm:det-product). From A4 you need division by a monic polynomial (@thm:pring-division) and irreducible cubics (@thm:irrt-degree-three). From Chapter 2 you need the skew polynomial ring $K[t; \sigma]$ (@prop:oreq-one-sided).
