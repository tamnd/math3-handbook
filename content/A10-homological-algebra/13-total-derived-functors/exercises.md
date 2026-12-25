---
title: Exercises
---

::: exercise exr:tdrf-integers {level=1}
Show that $\mathbf{R}\operatorname{Hom}(\mathbb{Z}, C) \cong C$ for each complex $C$ of abelian groups.
:::

::: exercise exr:tdrf-coprime {level=1}
Show that $\mathbb{Z}/2 \otimes^{\mathbf{L}} \mathbb{Z}/3 = 0$ and $\mathbf{R}\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}/3) = 0$.
:::

::: exercise exr:tdrf-exact {level=1}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be exact. Show that all complexes are an adapted class for $F$, and find $\mathbf{R}F$ and $\eta$.
:::

::: exercise exr:tdrf-dual-free {level=1}
Find the dual of the left module $R^n$ in degree $0$, and the dual of $Re$ for an element $e$ of $R$ with $e^2 = e$.
:::

::: exercise exr:tdrf-rational {level=2}
Let $C$ be a complex of abelian groups. Show that $H^i(\mathbb{Q} \otimes^{\mathbf{L}} C) \cong \mathbb{Q} \otimes H^i(C)$. When is $C \to \mathbb{Q} \otimes^{\mathbf{L}} C$ an isomorphism in $\mathsf{D}(\mathbb{Z})$?
:::

::: exercise exr:tdrf-profinite {level=2}
Show that $\mathbf{R}\operatorname{Hom}(\mathbb{Q}/\mathbb{Z}, \mathbb{Z}) \cong \widehat{\mathbb{Z}}[-1]$, where $\widehat{\mathbb{Z}}$ is the limit of the groups $\mathbb{Z}/n$.
:::

::: exercise exr:tdrf-adjoint-check {level=2}
Let $F = \mathbb{Z}/2 \otimes -$ and $G = \operatorname{Hom}(\mathbb{Z}/2, -)$ on abelian groups. Compute both sides of @eq:tdrf-adjoint-pair for $A = \mathbb{Z}/2$ and $B = \mathbb{Z}/2$, and for $A = \mathbb{Z}/2$ and $B = \mathbb{Z}/2[1]$.
:::

::: exercise exr:tdrf-base-change {level=2}
Prove @prop:tdrf-base-change. (Hint for part 3: take K-projective $E \to N$ over $S$ and $Q \to E$ over $R$, and a free resolution of the $R$-module $R'$.)
:::

::: exercise exr:tdrf-progenerator {level=2}
Show that $R^n$ with $n \geq 1$ is a tilting module. Find $S$ and $\Phi$.
:::

::: exercise exr:tdrf-k0 {level=2}
Show that derived equivalent rings have isomorphic groups $K_0$ of perfect complexes. Show that this group is $\mathbb{Z}^n$ for a finite dimensional algebra with $n$ simple modules.
:::

::: exercise exr:tdrf-center {level=3}
Let $T$ be a tilting module over $R$ and $S = \operatorname{End}_R(T)^{\mathrm{op}}$. Show that the centers of $R$ and $S$ are isomorphic. (Hint: show first that $R$ is the ring of $S$-linear endomorphisms of $T$, with $\operatorname{Hom}_R(-, T)$ applied to condition 3 of @def:tdrf-tilting.)
:::

::: exercise exr:tdrf-five {level=3}
Let $R$ be the algebra of @ex:tdrf-opening. Show that $\operatorname{Ext}^1_R([i, j], [i', j']) = k$ if $i' \leq i - 1 \leq j' < j$, and that it is $0$ otherwise. Deduce that $R$ has exactly five tilting modules that are sums of different indecomposable modules. Find their endomorphism algebras.
:::

::: exercise exr:tdrf-duality-groups {level=3}
Let $C$ be a complex of abelian groups with finitely generated cohomology, only finitely many groups different from $0$. Show that $C \cong C^{\vee\vee}$ and $H^n(C^\vee) \cong \operatorname{Hom}(H^{-n}(C), \mathbb{Z}) \oplus \operatorname{Ext}^1(H^{1-n}(C), \mathbb{Z})$.
:::

::: exercise exr:tdrf-global-dimension {level=3}
Let $R$ and $S$ be finite dimensional $k$-algebras with a $k$-linear derived equivalence. Show that $\operatorname{gl.dim} R$ is finite if and only if $\operatorname{gl.dim} S$ is. (Hint: which $X$ have $\sum_n \dim \operatorname{Hom}(P, X[n]) < \infty$ for all perfect $P$?)
:::

::: exercise exr:tdrf-broue {level=4 source=broue1990}
Let $G$ be a finite group with an abelian Sylow $p$-subgroup $P$. Broué's conjecture says that the principal blocks of $G$ and of the normalizer of $P$ have equivalent derived categories, over a large field of characteristic $p$. Let $G = A_5$ and $p = 2$, so that the normalizer is $A_4$. Count the simple modules of the two principal blocks, and compare with @exr:tdrf-k0.
:::

::: exercise exr:tdrf-two-enhancements {level=4 source=rizzardovandenbergh2019}
Let $K$ be a field that contains the field $k$, and let $F = K[t, t^{-1}]$ with $t$ in an even degree $n > 0$. Let $\mathcal{T}$ be the category of graded $F$-modules of finite rank. Show that every module in $\mathcal{T}$ is free, and that $\mathcal{T}$ has only one triangulated structure with the usual shift. The cited paper finds two different enhancements of $\mathcal{T}$ that are linear over $k$, for some $K$. What do the complexes of endomorphisms of $F$ in the two enhancements have in common?
:::

::: exercise exr:tdrf-dimensions {level=2 compute=true}
Use @alg:tdrf-quiver to find the dimensions of $\operatorname{Ext}^i(M, N)$ for all pairs of the six modules over $R$, and of the five modules over $R/ke_{13}$. Check from the first table that $T$ satisfies condition 2.
:::

::: exercise exr:tdrf-lean {level=2 lean=true}
State and prove in Lean with Mathlib that two total derived functors of $F$ on the right are isomorphic. Use the class `Functor.IsRightDerivedFunctor`.
:::

::: lean exr:tdrf-lean
:::
