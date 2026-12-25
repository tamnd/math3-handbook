---
title: Injective and projective complexes
---

## A category without roofs

With enough injectives, one part of the derived category needs no fractions at all.

::: theorem thm:dcat-injectives (Complexes of injective objects)
Let $\mathcal{A}$ have enough injectives, and let $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ be the full subcategory of $\mathsf{K}(\mathcal{A})$ of the complexes of injective objects that are bounded below.

1. For every complex $X$ and every $I$ in $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ the map $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(X, I) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(X, I)$ is bijective.
2. The functor $\mathsf{K}^+(\operatorname{Inj}\mathcal{A}) \to \mathsf{D}^+(\mathcal{A})$ is an equivalence of triangulated categories.
:::

::: proof
Part 1 is @prop:dcat-hom with @lem:resl-acyclic-maps. So the functor in part 2 is fully faithful. An object of $\mathsf{D}^+(\mathcal{A})$ is isomorphic to a complex $X$ that is bounded below, by @eq:dcat-truncation. By @thm:resl-complex-injective there is a quasi-isomorphism from $X$ to a complex of injective objects that is bounded below. So every object is isomorphic to one in the image. The cone of a morphism in $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ has injective terms and is bounded below, so $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ is a triangulated subcategory, and the functor is the restriction of $Q$.
:::

::: lean thm:dcat-injectives
:::

@fig:dcat-injectives shows the content of the theorem.

::: figure fig:dcat-injectives {fig=a10-dcat-injectives width=0.95}
The homotopy category above the derived category. Each column is a class of complexes that are joined by quasi-isomorphisms, and $Q$ makes one object of it. The strip of the complexes of injective objects meets every column in one point, up to homotopy equivalence.
:::

In particular $\operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(X, Y)$ is a set for every $Y$ in $\mathsf{D}^+(\mathcal{A})$. An inverse functor sends $X$ to an injective resolution $I_X$, and a morphism to its lift, which is unique up to homotopy. So the comparison theorem of Chapter 3 says that "take a resolution" is a functor. If we follow it by a left exact functor $F$ and take cohomology, we get the $R^iF$ of Chapter 4. Chapter 13 studies the complex $F(I_X)$ before cohomology is taken.

::: example ex:dcat-rationals (Morphisms from the rational numbers)
Let $I$ be the injective resolution $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ of $\mathbb{Z}$, in the degrees $0$ and $1$. By the theorem, $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(\mathbb{Q}, \mathbb{Z}[1])$ is the group of homotopy classes of morphisms $\mathbb{Q} \to I[1]$. These are all homomorphisms $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$, modulo those that lift to $\mathbb{Q} \to \mathbb{Q}$. The group is not $0$ (@prop:exto-ext-q-z). Each nonzero element is a morphism of complexes into $I[1]$, but there is no nonzero morphism of complexes $\mathbb{Q} \to \mathbb{Z}[1]$.
:::

The dual statement holds with all arrows reversed. If $\mathcal{A}$ has enough projectives, the complexes of projective objects that are bounded above form a triangulated category that is equivalent to $\mathsf{D}^-(\mathcal{A})$ (@exr:dcat-projectives).

## Finitely generated modules

Many complexes of large modules have small cohomology. An injective resolution of $\mathbb{Z}$ is an example. Is it better to work with all modules or with the finitely generated ones? Over a Noetherian ring both choices give the same answer.

::: proposition prop:dcat-finitely-generated (Small resolutions) {lean="none: the proof is long and is left to a later pass"}
Let $R$ be left Noetherian.

1. Let $X$ be a complex of $R$-modules with $H^i(X) = 0$ for $i > m$, and let all $H^i(X)$ be finitely generated. There is a complex $P$ of finitely generated free modules with $P^i = 0$ for $i > m$, and a quasi-isomorphism $P \to X$.
2. Let $\mathsf{mod}_R$ be the category of the finitely generated $R$-modules. The functor $\mathsf{D}^b(\mathsf{mod}_R) \to \mathsf{D}^b(R)$ is fully faithful. Its image consists, up to isomorphism, of the complexes with finitely generated cohomology.
:::

::: proof
*Part 1.* Replace $X$ by $\tau^{\le m}X$. We build $P$ downward. Suppose that $P_n$ is a complex of finitely generated free modules in the degrees $n, \dots, m$, and that $f\colon P_n \to X$ is an isomorphism on $H^i$ for $i > n$ and onto on $H^n$. We begin with $P_{m+1} = 0$. The cone $C$ of $f$ has $H^i(C) = 0$ for $i \geq n$. Its module $H^{n-1}(C)$ is an extension of a submodule of $H^n(P_n)$ by a quotient of $H^{n-1}(X)$, so it is finitely generated. Choose a finitely generated free module $F$ and a map $F \to Z^{n-1}(C) \subseteq P_n^n \oplus X^{n-1}$ whose image generates $H^{n-1}(C)$. Write it as $v \mapsto (p(v), x(v))$. That these are cocycles says $dp = 0$ and $fp + dx = 0$. Put $F$ in degree $n - 1$ of the new complex $P_{n-1}$, with $d = -p$ and $f = x$ on $F$. Then $f$ is a morphism. In its cone the elements of $F$ have the coboundaries $(p(v), x(v))$. So the cone has no cohomology in the degrees $i \geq n - 1$, and the condition holds for $n - 1$. The union of the $P_n$ is $P$.

*Part 2.* Let $X$ and $Y$ be bounded complexes of finitely generated modules, and let $P \to X$ be as in part 1. In both categories the group of morphisms $X \to Y$ is $\operatorname{Hom}_{\mathsf{K}}(P, Y)$, by @prop:dcat-hom and @cor:resl-complex-projective. Now let $X$ be a complex in $\mathsf{D}^b(R)$ with finitely generated cohomology, and let $P \to X$ be as in part 1. If $H^i(X) = 0$ for $i < n$, then $X \leftarrow P \to \tau^{\ge n}P$ are quasi-isomorphisms, and $\tau^{\ge n}P$ is a bounded complex of finitely generated modules.
:::

::: check chk:dcat-injectives
1. Let $I$ and $J$ be injective resolutions of the same object. Which statement of @thm:dcat-injectives gives a homotopy equivalence between them?
2. The proof of @thm:dcat-injectives uses a complex $I$ that is bounded below. Where?
3. Is $\mathbb{Q}/\mathbb{Z}$ in the image of $\mathsf{D}^b(\mathsf{mod}_{\mathbb{Z}}) \to \mathsf{D}^b(\mathbb{Z})$?
:::
