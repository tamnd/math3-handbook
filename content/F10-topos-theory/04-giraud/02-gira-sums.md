---
title: Sums
---

In sets, a map $f \colon Y \to X_1 \sqcup X_2$ splits $Y$ into the two parts $f^{-1}(X_1)$ and $f^{-1}(X_2)$, and $Y$ is their sum. This section states this property for any category with pullbacks, and proves it for sheaves.

## Disjoint and stable coproducts

::: definition def:gira-disjoint (Disjoint and stable coproducts) {lean="none: Mathlib has the first part as CategoryTheory.Limits.CoproductDisjoint, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with pullbacks. Let $(X_i)_{i \in I}$ be a family of objects with a coproduct $X = \coprod_i X_i$ and the injections $\iota_i \colon X_i \to X$.

1. The coproduct is a **disjoint coproduct** if each $\iota_i$ is a mono, and the pullback of $\iota_i$ and $\iota_j$ is an initial object for all $i \neq j$.
2. The coproduct is *stable under pullback* if the following holds for each map $f \colon Y \to X$. Let $Y_i = Y \times_X X_i$ be the pullback of $\iota_i$ along $f$. Then the projections $Y_i \to Y$ make $Y$ a coproduct of the family $(Y_i)_{i \in I}$.

The category $\mathcal{E}$ has *disjoint and stable small coproducts* if each family indexed by a set has a coproduct with both properties.
:::

The empty family is a family indexed by a set. Its coproduct is an initial object $0$. For it, part 2 says that each object $Y$ with a map $Y \to 0$ is initial. An initial object with this property is called *strict*. So each map $Y \to 0$ into a strict initial object is an isomorphism, since $Y$ and $0$ are then both initial.

In $\mathsf{Set}$ the coproduct is the disjoint union. The injections are injective, and two different injections have an empty pullback. For $f \colon Y \to X$, the pullback $Y_i$ is $f^{-1}(X_i)$, and these sets form a partition of $Y$. The initial object $\varnothing$ is strict, since the only map into $\varnothing$ has the domain $\varnothing$. @fig:gira-split shows a map into a sum of two sets.

::: figure fig:gira-split {fig=f10-gira-split width=0.85}
A map $f$ from a set $Y$ of seven points into the sum $X_1 \sqcup X_2$. The two parts $f^{-1}(X_1)$ and $f^{-1}(X_2)$ of $Y$ are shaded. Each point of $Y$ lies in exactly one part. The program checks that the parts are the pullbacks of the two injections along $f$ and that they form a partition of $Y$.
:::

::: example ex:gira-ab-sum (A sum of abelian groups that does not split)
In $\mathsf{Ab}$ the coproduct of $\mathbb{Z}$ with itself is $\mathbb{Z} \oplus \mathbb{Z}$, with $\iota_1(m) = (m, 0)$ and $\iota_2(n) = (0, n)$. The injections are monos, and their pullback is the zero group, which is initial. So this coproduct is disjoint.

It is not stable. Let $\delta(n) = (n, n)$ be the diagonal $\mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$. The pullback of $\iota_1$ along $\delta$ is the subgroup of the $n$ with $(n, n)$ in the image of $\iota_1$, and this is $\{0\}$. The same holds for $\iota_2$. The coproduct of the two pullbacks is $0 \oplus 0 = 0$, and it is not $\mathbb{Z}$. The initial object $0$ is not strict either, since the map $\mathbb{Z} \to 0$ is not an isomorphism.
:::

## Sums of sheaves

::: proposition prop:gira-sums (Sums of sheaves) {lean="none: Mathlib has the finite case as an instance of CategoryTheory.FinitaryExtensive in the file Sites/LeftExact, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site. Then $\mathsf{Sh}(\mathcal{C}, J)$ has disjoint and stable small coproducts. In particular, its initial object is strict.
:::

::: proof
Let $(F_i)_{i \in I}$ be a family of sheaves indexed by a set. Let $P$ be its coproduct in $\mathsf{PSh}(\mathcal{C})$, with the injections $\iota_i$. By part 2 of @prop:shfs-limits-colimits, $\mathbf{a} P$ is the coproduct in sheaves, with the injections $\mathbf{a} \iota_i$, up to the isomorphisms $\mathbf{a} F_i \cong F_i$ of @thm:shfs-sheafification.

*Disjoint.* At each stage, $P(c)$ is the disjoint union of the sets $F_i(c)$. So each $\iota_i$ is injective, and the pullback of $\iota_i$ and $\iota_j$ for $i \neq j$ is the empty presheaf $0$. The functor $\mathbf{a}$ preserves pullbacks by @thm:shfs-sheafification. A map $m$ is a mono exactly when the two projections of the pullback of $m$ with itself are equal, so $\mathbf{a}$ also preserves monos. Thus each $\mathbf{a} \iota_i$ is a mono. The pullback of $\mathbf{a} \iota_i$ and $\mathbf{a} \iota_j$ is $\mathbf{a} 0$. This is the initial sheaf, since the left adjoint $\mathbf{a}$ preserves colimits (@thm:adj-preserves-limits), and the initial object is the colimit of the empty diagram.

*Stable.* This is part 3 of @prop:shfs-limits-colimits, applied to the coproduct cocone. The empty family is a small family too, so the initial sheaf is strict.
:::

The proof uses only that $\mathbf{a}$ exists and preserves finite limits.

## A map into a sum splits its domain

Let $\mathcal{E}$ have disjoint and stable coproducts, and let $f \colon Y \to X = X_1 \sqcup X_2$. Then $Y$ is the sum of $Y_1 = Y \times_X X_1$ and $Y_2 = Y \times_X X_2$ by stability. The two parts meet in an initial object. The pullback $Y_1 \times_Y Y_2$ has a map to the pullback of $\iota_1$ and $\iota_2$, which is initial, so $Y_1 \times_Y Y_2$ is initial since $0$ is strict. Thus $Y$ splits into two disjoint parts, as in sets. The next lemma computes a pullback of two sums, and the later sections use it often.

::: lemma lem:gira-sum-pullback (Pullback of two sums) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ have pullbacks and stable small coproducts. Let $a_i \colon A_i \to X$ for $i \in I$ and $b_j \colon B_j \to X$ for $j \in J$ be maps, with the induced maps $a \colon \coprod_i A_i \to X$ and $b \colon \coprod_j B_j \to X$. Then the pullback of $a$ and $b$ is the coproduct of the objects $A_i \times_X B_j$ for $(i, j) \in I \times J$.
:::

::: proof
Let $Q$ be the pullback of $a$ and $b$, with the projection $p \colon Q \to \coprod_i A_i$. By stability along $p$, $Q$ is the coproduct of the objects $Q_i = Q \times_{\coprod A} A_i$. By @prop:lim-pasting, $Q_i$ is the pullback of $a_i$ and $b$. The projection $Q_i \to \coprod_j B_j$ and stability again make $Q_i$ the coproduct of the objects $Q_i \times_{\coprod B} B_j$. By @prop:lim-pasting once more, each of these is the pullback $A_i \times_X B_j$ of $a_i$ and $b_j$. A coproduct of coproducts is a coproduct over the pairs $(i, j)$.
:::

::: check chk:gira-sums
1. In $\mathsf{Set}$, let $f \colon \{1, 2, 3, 4\} \to \{a\} \sqcup \{b, c\}$ send $1, 2$ to $a$ and $3, 4$ to $c$. Find the two parts of the domain.
2. In $\mathsf{Ab}$, find the pullback of $\iota_1$ along the map $\mathbb{Z} \to \mathbb{Z} \oplus \mathbb{Z}$, $n \mapsto (2n, 0)$. Does this map split its domain?
3. On a space $X$, describe the initial sheaf, and explain why a sheaf $F$ with a map $F \to 0$ has $F(U) = \varnothing$ for each nonempty open $U$.
:::
