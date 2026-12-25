---
title: Invertible sheaves
---

## Sheaves with an inverse

::: definition def:lbd-invertible (Invertible sheaf) {lean="none: the definition is left to a later pass, with the results that use it"}
An **invertible sheaf** on a scheme $X$ is an $\mathcal{O}_X$-module that is locally free of rank $1$ (@def:qcoh-locally-free). We also call it a [[algebraic-line-bundle|line bundle]].
:::

The name has a reason. For an $\mathcal{O}_X$-module $\mathcal{L}$ we write $\mathcal{L}^\vee = \mathcal{H}om(\mathcal{L}, \mathcal{O}_X)$ for its [[sheaf-hom|dual]].

::: proposition prop:lbd-inverse (Invertible means locally free of rank one) {lean="none: the statement uses invertible sheaves, which this library has not stated yet"}
Let $X$ be a scheme.

1. If $\mathcal{L}$ is locally free of rank $1$, then so is $\mathcal{L}^\vee$, and $\mathcal{L}^\vee \otimes \mathcal{L} \to \mathcal{O}_X$, $\lambda \otimes s \mapsto \lambda(s)$, is an isomorphism.
2. If $\mathcal{F}$ and $\mathcal{G}$ are $\mathcal{O}_X$-modules with $\mathcal{F} \otimes \mathcal{G} \cong \mathcal{O}_X$, then $\mathcal{F}$ is locally free of rank $1$.
:::

::: proof
1. The claim is local, so let $\mathcal{L} = \mathcal{O}_X e$. Then $\mathcal{L}^\vee = \mathcal{O}_X\lambda$ with $\lambda(e) = 1$, and $\lambda \otimes e \mapsto 1$.
2. Let $\varphi : \mathcal{F} \otimes \mathcal{G} \to \mathcal{O}_X$ be the isomorphism, and $x \in X$. On an affine open neighbourhood $U$ of $x$ we have $1 = \varphi(\sum_{i = 1}^r f_i \otimes g_i)$ with sections $f_i$ of $\mathcal{F}$ and $g_i$ of $\mathcal{G}$. Consider $\alpha : \mathcal{F}|_U \to \mathcal{O}_U^r$, $f \mapsto (\varphi(f \otimes g_i))_i$, and $\beta : \mathcal{O}_U^r \to \mathcal{F}|_U$, $(a_i) \mapsto \sum a_if_i$. The composite $\beta\alpha$ sends $f$ to $\sum_i \varphi(f \otimes g_i)f_i$. It is the composite of the isomorphism
$$ \mathcal{F} \to \mathcal{F} \otimes \mathcal{G} \otimes \mathcal{F}, \qquad f \mapsto \textstyle\sum_i f \otimes g_i \otimes f_i , $$
with the isomorphism $\varphi \otimes 1$. The first map is an isomorphism, because $1 \mapsto \sum g_i \otimes f_i$ is the inverse of $\mathcal{G} \otimes \mathcal{F} \to \mathcal{O}_X$, $g \otimes f \mapsto \varphi(f \otimes g)$. So $\beta\alpha$ is an automorphism of $\mathcal{F}|_U$, and $\mathcal{F}|_U$ is isomorphic to a direct summand of $\mathcal{O}_U^r$. Hence it is quasi-coherent, and it comes from a finitely generated projective module over $\mathcal{O}_X(U)$. This module has a finite presentation, and its localization at each prime is free (@thm:flt-local-free). So $\mathcal{F}|_U$ is locally free by @prop:qcoh-free-modules. The same holds for $\mathcal{G}$. The product of the ranks is $1$, so the rank of $\mathcal{F}$ is $1$.
:::

The tensor product of two invertible sheaves is invertible. It is associative and commutative up to isomorphism, and $\mathcal{O}_X$ is neutral. So we get a group.

::: definition def:lbd-picard (Picard group) {lean="none: Mathlib has no the Picard group of a scheme"}
The **Picard group of a scheme** $X$ is the group $\operatorname{Pic}(X)$ of the isomorphism classes of invertible sheaves on $X$, with the tensor product. The inverse of the class of $\mathcal{L}$ is the class of $\mathcal{L}^\vee$.
:::

We write $\mathcal{L}^{-n} = (\mathcal{L}^\vee)^n$ for $n \geq 1$, and $\mathcal{L}^0 = \mathcal{O}_X$. The pullback along a morphism $f : X \to Y$ keeps tensor products and local freeness (@prop:qcoh-pullback-rules). So it gives a homomorphism $f^\ast : \operatorname{Pic}(Y) \to \operatorname{Pic}(X)$. For a smooth projective curve this is the Picard group of G7.

## Units on the overlaps

Let $\mathcal{L}$ be invertible on $X$ and $X = \bigcup_i U_i$ an open cover with bases $e_i$ of $\mathcal{L}|_{U_i}$. On $U_i \cap U_j$ there is exactly one unit $g_{ij}$ with $e_j = g_{ij}e_i$. These are the *transition functions*. A section $s = s_ie_i$ satisfies $s_i = g_{ij}s_j$, and
$$ g_{ij}g_{jl} = g_{il} \quad \text{on } U_i \cap U_j \cap U_l . $$ {#eq:lbd-cocycle}

::: proposition prop:lbd-transition (Line bundles from units) {lean="none: the statement uses invertible sheaves, which this library has not stated yet"}
Let $X = \bigcup_i U_i$ be an open cover.

1. Each family of units $g_{ij} \in \mathcal{O}_X(U_i \cap U_j)^\times$ with @eq:lbd-cocycle is the family of transition functions of an invertible sheaf that is free on each $U_i$.
2. Two families $(g_{ij})$ and $(g_{ij}')$ give isomorphic sheaves if and only if there are $u_i \in \mathcal{O}_X(U_i)^\times$ with $g_{ij}' = g_{ij}u_j/u_i$.
3. The products $g_{ij}g_{ij}'$ are the transition functions of the tensor product, and the $g_{ij}^{-1}$ those of the dual.
:::

::: proof
1. Glue the sheaves $\mathcal{O}_{U_i}e_i$ with $e_j \mapsto g_{ij}e_i$ (@thm:lrs-glue-sheaves). The condition there is @eq:lbd-cocycle. These maps are linear, so the glued sheaf is an $\mathcal{O}_X$-module.
2. An isomorphism sends the basis $e_i'$ to a basis $u_ie_i$ of the first sheaf, and then $u_je_j = g_{ij}'u_ie_i$. Conversely, such $u_i$ define an isomorphism on each $U_i$, and these agree on the overlaps.
3. We have $e_j \otimes e_j' = g_{ij}g_{ij}'\,e_i \otimes e_i'$. For the dual bases $e_j^\vee = g_{ij}^{-1}e_i^\vee$.
:::

::: example ex:lbd-p1 (The projective line over a field)
Let $k$ be a field and $\mathcal{L}$ invertible on $\mathbb{P}^1_k = U_0 \cup U_1$. A module that is locally free of rank $1$ over the principal ideal domain $k[x_1/x_0]$ is free, by @prop:lbd-dedekind below. So $\mathcal{L}$ is free on $U_0$ and on $U_1$, and it is given by one unit $g_{01}$ of $k[t, t^{-1}]$ with $t = x_1/x_0$. The units are $ct^d$ with $c \in k^\times$ and $d \in \mathbb{Z}$. The units on $U_0$ and on $U_1$ are the constants. So $\operatorname{Pic}(\mathbb{P}^1_k) \cong \mathbb{Z}$, and $d$ belongs to $\mathcal{O}(d)$, whose bases are $x_0^d$ and $x_1^d$.
:::

If the two lines are glued by $u = t$ and not by $u = t^{-1}$, the same computation gives $\mathbb{Z}$ for the line with two origins (@exr:lbd-two-origins).

## Ideal classes

::: proposition prop:lbd-dedekind (Fractional ideals and the Picard group)
Let $A$ be a domain with the field of fractions $K$. The rule $I \mapsto \widetilde{I}$ gives an isomorphism from the group of invertible fractional ideals modulo the principal ones onto $\operatorname{Pic}(\operatorname{Spec} A)$. For a Dedekind domain $A$ it is an isomorphism
$$ \operatorname{Cl}(A) \cong \operatorname{Pic}(\operatorname{Spec} A) $$ {#eq:lbd-dedekind}
from the class group of A7 (@def:dede-class-group).
:::

::: proof
*The sheaf is invertible.* Let $I$ be an invertible fractional ideal. It is a finitely generated projective module by @lem:dede-invertible. So it is of finite presentation, and $I_{\mathfrak{p}}$ is free for each prime $\mathfrak{p}$ (@thm:flt-local-free). Its rank is $1$, since $I \otimes_A K = K$. By @prop:qcoh-free-modules the sheaf $\widetilde{I}$ is invertible.

*It is a homomorphism.* The map $I \otimes_A J \to IJ$ is onto. At a prime $\mathfrak{p}$ we have $I_{\mathfrak{p}} = aA_{\mathfrak{p}}$ with $a \neq 0$, and the map becomes $a \otimes b \mapsto ab$, which is injective. So it is an isomorphism, and $\widetilde{I} \otimes \widetilde{J} \cong \widetilde{IJ}$.

*The kernel.* The sheaf $\widetilde{I}$ is free exactly when there is an isomorphism $A \to I$ of modules. This means $I = \alpha A$, where $\alpha$ is the image of $1$.

*It is onto.* Let $\mathcal{L}$ be invertible, $\mathcal{L} = \widetilde{M}$. The module $M$ is finitely generated (@prop:qcoh-finite-type). The kernel of an onto map $A^n \to M$ is locally a direct summand of $A^n$, so it is finitely generated for the same reason. So $M$ is of finite presentation and locally free, hence projective (@prop:flt-projective). It has no torsion, since this holds at each prime. So $M$ is a submodule of $M \otimes_A K \cong K$, and as such it is a finitely generated nonzero fractional ideal. A projective fractional ideal is invertible, as we saw in A7 after @lem:dede-invertible.

If $A$ is a Dedekind domain, then each nonzero fractional ideal is invertible (@thm:dede-invertible).
:::

::: lean prop:lbd-dedekind
:::

For a principal ideal domain both groups are $0$. For $A = \mathbb{Z}[\sqrt{-5}]$ the class group has two elements (@prop:dede-class-z-sqrt-5). So up to isomorphism there are two line bundles on $\operatorname{Spec}\mathbb{Z}[\sqrt{-5}]$: the structure sheaf and $\widetilde{P}$.

On the spectrum of a local ring each invertible sheaf is free, because the only open set that contains the closed point is the whole space. So $\operatorname{Pic}$ sees how the local pieces fit together, and nothing else.

::: check chk:lbd-picard
1. Let $\mathcal{L}$ be invertible on $X$ and $s \in \Gamma(X, \mathcal{L})$ a section that generates each stalk. Show that $\mathcal{L} \cong \mathcal{O}_X$.
2. The sheaf $\mathcal{L}$ has the transition function $g_{01} = -t^2$ on $\mathbb{P}^1_{\mathbb{Q}}$. Which $\mathcal{O}(d)$ is it? Find its sections.
3. Compute $\operatorname{Pic}$ of $\operatorname{Spec}\mathbb{Z}/12$ and of $\operatorname{Spec} k[\varepsilon]/(\varepsilon^2)$.
4. Let $f : \mathbb{P}^1_k \to \mathbb{P}^1_k$ be $(x_0 : x_1) \mapsto (x_0^3 : x_1^3)$. Describe $f^\ast$ on $\operatorname{Pic}(\mathbb{P}^1_k) = \mathbb{Z}$.
:::
