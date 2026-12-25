---
title: Unbounded complexes
---

## The right definition

For complexes without bounds, projective terms are not enough. What we need is the hypothesis of @prop:dcat-hom, so we make it a definition [@spaltenstein1988].

::: definition def:dcat-k-injective (K-injective and K-projective)
A complex $I$ is a **K-injective complex** if $\operatorname{Hom}^\bullet(N, I)$ is acyclic for every acyclic complex $N$. A complex $P$ is a **K-projective complex** if $\operatorname{Hom}^\bullet(P, N)$ is acyclic for every acyclic $N$.
:::

::: lean def:dcat-k-injective
:::

By @thm:chcx-hom-cohomology this says that every morphism $N \to I$, or $P \to N$, is homotopic to $0$. We have two families of examples. Complexes of injective objects that are bounded below are K-injective (@lem:resl-acyclic-maps), and complexes of projective objects that are bounded above are K-projective (@cor:resl-complex-projective).

::: example ex:dcat-not-k-projective (Free terms and not K-projective)
Let $C$ be the complex over $\mathbb{Z}/4$ with $C^i = \mathbb{Z}/4$ and $d^i = 2$ for all $i \in \mathbb{Z}$. Its terms are free. By @prop:chcx-not-contractible it is acyclic, and $1_C$ is not homotopic to $0$. So $C$ is neither K-projective nor K-injective. In $\mathsf{D}(\mathbb{Z}/4)$ it is a zero object, but $C \otimes \mathbb{Z}/2$ has cohomology in every degree. So one may not compute a derived functor with $C$.
:::

::: lemma lem:dcat-k-closure (Closure) {lean="none: the proof is long and is left to a later pass"}
The K-projective complexes of $R$-modules are closed under shifts, direct sums and direct summands. If two objects of a distinguished triangle in $\mathsf{K}(R)$ are K-projective, so is the third one. A quasi-isomorphism between K-projective complexes is a homotopy equivalence. The same holds for K-injective complexes with products in the place of direct sums.
:::

::: proof
Let $N$ be acyclic. The functor $\operatorname{Hom}_{\mathsf{K}(R)}(-, N)$ sends direct sums to products, and distinguished triangles to long exact sequences. This gives the first two sentences. For the third one, let $s\colon P \to P'$ be a quasi-isomorphism of K-projective complexes. By @prop:dcat-hom, $Q$ is bijective on the morphisms between $P$ and $P'$ in both directions. So the inverse of $Q(s)$ comes from a homotopy inverse of $s$. The proof for K-injective complexes is dual.
:::

## Every complex of modules has a resolution

::: theorem thm:dcat-unbounded (Resolutions without bounds) {lean="none: the proof needs K-injective resolutions of unbounded complexes, which Mathlib does not have"}
Let $X$ be any complex of $R$-modules.

1. There is a quasi-isomorphism $P \to X$ from a K-projective complex with projective terms.
2. There is a quasi-isomorphism $X \to I$ to a K-injective complex with injective terms.
:::

The idea for part 1 is in @fig:dcat-telescope. The complex $X$ is the union of the truncations $\tau^{\le n}X$. These are bounded above and have resolutions $P_n$. The squares between them commute only up to homotopy, so one cannot take a union of the $P_n$. The telescope of Chapter 11 can be formed.

::: figure fig:dcat-telescope {fig=a10-dcat-telescope width=0.95}
The truncations of a complex and their resolutions. Below, each bar covers the degrees in which $\tau^{\le n}X$ can have terms, and the bars grow to $X$. Above, the resolutions $P_n$ and the morphisms $j_n$. The telescope of the upper row is $P$.
:::

::: proof
*Part 1.* For $n \geq 0$ let $X_n = \tau^{\le n}X$ with the inclusions $i_n\colon X_n \to X_{n+1}$. By @cor:resl-complex-projective there are quasi-isomorphisms $\varepsilon_n\colon P_n \to X_n$ from complexes of projective modules that are bounded above, and there are $j_n\colon P_n \to P_{n+1}$ such that $\varepsilon_{n+1}j_n$ and $i_n\varepsilon_n$ are homotopic. Let $1 - j$ be the endomorphism of $\bigoplus P_n$ that sends $x \in P_n$ to $x - j_n(x)$, and define $1 - i$ on $\bigoplus X_n$ in the same way. Let $P$ be the cone of $1 - j$. It has projective terms, and it is K-projective by @lem:dcat-k-closure.

The square with the sides $1 - j$, $1 - i$ and twice $\bigoplus \varepsilon_n$ commutes in $\mathsf{K}(R)$. So there is a morphism from $P$ to the cone of $1 - i$ that completes a morphism of triangles. By the five lemma for cohomology it is a quasi-isomorphism. The sequence
$$ 0 \to \bigoplus\nolimits_n X_n \xrightarrow{1 - i} \bigoplus\nolimits_n X_n \to X \to 0 $$ {#eq:dcat-telescope}
is exact, since each element of $X$ lies in some $X_n$. So the cone of $1 - i$ is quasi-isomorphic to $X$ by @prop:lexh-ses-cone. The composite $P \to X$ is a quasi-isomorphism.

*Part 2.* Let $X_n = \tau^{\ge -n}X$ with the quotient maps $q_n\colon X_{n+1} \to X_n$. In each degree $q_n$ is onto, and it is the identity for large $n$. So the limit of the tower is $X$, and by @thm:drvf-lim the sequence
$$ 0 \to X \to \prod\nolimits_n X_n \xrightarrow{1 - q} \prod\nolimits_n X_n \to 0 $$ {#eq:dcat-cotelescope}
is exact. Let $X_n \to I_n$ be quasi-isomorphisms to complexes of injective modules that are bounded below. By @prop:resl-qis-hom there are morphisms $p_n\colon I_{n+1} \to I_n$ over $q_n$, up to homotopy. Let $I$ be the cone of $1 - p$ on $\prod I_n$, shifted by $-1$. It has injective terms, and it is K-injective by @lem:dcat-k-closure.

Products of modules are exact, so $\prod X_n \to \prod I_n$ is a quasi-isomorphism. As in part 1 it gives a quasi-isomorphism from $\operatorname{cone}(1 - q)[-1]$ to $I$. The morphism $x \mapsto ((x_n)_n, 0)$ from $X$ to $\operatorname{cone}(1 - q)[-1]$ is a quasi-isomorphism too. This is the dual of @prop:lexh-ses-cone for @eq:dcat-cotelescope. The composite $X \to I$ is the one we want.
:::

So every group of morphisms in $\mathsf{D}(R)$ can be computed without roofs. For all complexes $X$ and $Y$ of $R$-modules, with $P \to X$ and $Y \to I$ as in the theorem,
$$ \operatorname{Hom}_{\mathsf{D}(R)}(X, Y[n]) \cong H^n\operatorname{Hom}^\bullet(P, Y) \cong H^n\operatorname{Hom}^\bullet(X, I) . $$ {#eq:dcat-hom-unbounded}
In particular it is a set. The K-projective complexes form a full triangulated subcategory of $\mathsf{K}(R)$ that is equivalent to $\mathsf{D}(R)$, and so do the K-injective ones.

Part 2 uses that products of modules are exact. For sheaves this is false, so this proof does not work there. The statement is still true, with other proofs.

::: theorem thm:dcat-spaltenstein (Sheaves and Grothendieck categories) {lean="none: the proof needs K-injective resolutions of unbounded complexes, which Mathlib does not have"}
1. Let $\mathcal{O}$ be a sheaf of rings on a space. Every complex of sheaves of $\mathcal{O}$-modules has a quasi-isomorphism to a K-injective complex.
2. The same is true for every complex in a Grothendieck category.
:::

Part 1 is a theorem of Spaltenstein [@spaltenstein1988], and part 2 is proved in [@alonsojeremiassouto2000]. We do not prove them. With them, $\operatorname{Hom}(X, Y)$ is a set in $\mathsf{D}(\mathcal{A})$ for each Grothendieck category $\mathcal{A}$.

::: check chk:dcat-unbounded
1. Is every complex of vector spaces over a field K-projective?
2. In the proof of part 1, why is the map $1 - i$ of @eq:dcat-telescope injective?
3. Let $P$ be K-projective and acyclic. Show that $P$ is contractible.
:::
