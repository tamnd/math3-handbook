---
title: A table of abelian groups
---

## Three kinds of modules

@fig:injf-dual-triangles puts the three properties of this chapter and Chapter 3 side by side. A projective module lifts maps along surjective maps, an injective module extends maps along injective maps, and a flat module keeps injective maps injective after tensoring. For each kind, one of the functors $\operatorname{Hom}_R(P, -)$, $\operatorname{Hom}_R(-, E)$ and $- \otimes_R N$ becomes exact.

::: figure fig:injf-dual-triangles {fig=a6-injf-dual-triangles width=0.95}
Three properties of a module. (a) $P$ is projective: each map $P \to C$ lifts along each surjective map $B \to C$. (b) $E$ is injective: each map $A \to E$ extends along each injective map $A \to B$. (c) $N$ is flat: each injective map $A \to B$ stays injective after $- \otimes N$.
:::

Each projective module is flat (@prop:injf-projective-flat), and over a commutative ring $N$ is flat exactly when $N^+$ is injective (@prop:injf-lambek). Over a principal ideal domain the three properties are easy to test. A finitely generated module is projective exactly when it is free (@thm:proj-pid-free), a module is flat exactly when it has no torsion (@thm:injf-flat-torsion-free), and a module is injective exactly when it is divisible (@thm:injf-pid-divisible). Over $\mathbb{Z}$, each projective module is free, since it is a subgroup of a free group, and a subgroup of a free abelian group is free [@rotman1995, Chapter 10].

## The table

@fig:injf-table marks eight $\mathbb{Z}$-modules. Here $\mathbb{Z}^{(\mathbb{N})}$ is the direct sum of countably many copies of $\mathbb{Z}$, and $\mathbb{Z}^{\mathbb{N}}$ is their product.

::: figure fig:injf-table {fig=a6-injf-table width=0.9}
Eight $\mathbb{Z}$-modules and five properties: finitely generated, free, projective, flat and injective. A filled dot marks a property that the module has, and an open circle one that it does not have. Over $\mathbb{Z}$, flat means without torsion, and injective means divisible.
:::

The reasons for the marks are these.

- $\mathbb{Z}$ and $\mathbb{Z}^{(\mathbb{N})}$ are free, so projective and flat. They are not divisible.
- $\mathbb{Z}/n$ with $n \geq 2$ has torsion, so it is not flat, and it is finite, so it is not divisible.
- $\mathbb{Z}^{\mathbb{N}}$ has no torsion, so it is flat. It is not free (@thm:pidm-baer-specker), so not projective, and it is not divisible.
- $\mathbb{Z}_{(p)}$ and $\mathbb{Q}$ are flat by @prop:injf-localization-exact, and they are not finitely generated, since a finitely generated subgroup of $\mathbb{Q}$ has a common denominator. A nonzero projective group has a nonzero map to $\mathbb{Z}$, by the proof of @prop:injf-q-not-projective, and these two groups have none (@exr:injf-zp-not-projective). $\mathbb{Q}$ is divisible, and $\mathbb{Z}_{(p)}$ is not, since $1 \notin p\mathbb{Z}_{(p)}$.
- $\mathbb{Q}/\mathbb{Z}$ and $\mathbb{Z}(p^\infty)$ are divisible, so injective. They are torsion groups, so they are not flat, and they are not finitely generated.

A nonzero finitely generated group $A$ is never divisible. By @cor:snf-abelian-groups, $A \cong \mathbb{Z}^r \oplus T$ with $T$ finite. If $r > 0$, then $A$ maps onto $\mathbb{Z}$, and a quotient of a divisible group is divisible (@exr:injf-quotient-divisible). If $r = 0$, then $A$ is finite. So no nonzero finitely generated abelian group is injective.
