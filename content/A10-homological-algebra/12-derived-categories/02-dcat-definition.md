---
title: The derived category
---

## The quotient by the acyclic complexes

Let $\mathcal{A}$ be an abelian category, and let $\mathcal{N}$ be the full subcategory of the acyclic complexes in $\mathsf{K}(\mathcal{A})$. It is closed under shifts and isomorphisms. For a distinguished triangle the long exact sequence of cohomology shows that the third complex is acyclic if the other two are. It is also closed under direct summands. So $\mathcal{N}$ is a thick subcategory. The morphisms that Verdier's quotient inverts are those with an acyclic cone, and these are the quasi-isomorphisms (@cor:lexh-cone-qis).

::: definition def:dcat-derived-category (Derived category)
The **derived category** of $\mathcal{A}$ is the Verdier quotient
$$ \mathsf{D}(\mathcal{A}) = \mathsf{K}(\mathcal{A})/\mathcal{N} , \qquad Q\colon \mathsf{K}(\mathcal{A}) \to \mathsf{D}(\mathcal{A}) . $$ {#eq:dcat-quotient}
The full subcategories $\mathsf{D}^+(\mathcal{A})$, $\mathsf{D}^-(\mathcal{A})$ and $\mathsf{D}^b(\mathcal{A})$ consist of the complexes whose cohomology is bounded below, bounded above, and bounded. For a ring $R$ we write $\mathsf{D}(R)$ for $\mathsf{D}(\mathsf{Mod}_R)$, with left modules.
:::

::: lean def:dcat-derived-category
:::

A pair $A \xleftarrow{s} W \xrightarrow{f} B$ with a quasi-isomorphism $s$ is a **roof** from $A$ to $B$, and it stands for the morphism $Q(f)Q(s)^{-1}$. To compose two roofs one completes the middle to a square, as in @fig:dcat-roof.

::: figure fig:dcat-roof {fig=a10-dcat-roof width=0.95}
The composite of two roofs. The colored arrows are quasi-isomorphisms. The upper square exists because the quasi-isomorphisms in the homotopy category admit a calculus of fractions, and it commutes up to homotopy.
:::

::: proposition prop:dcat-roofs (Morphisms of the derived category)
1. Every morphism $A \to B$ in $\mathsf{D}(\mathcal{A})$ is a left roof $A \leftarrow W \to B$, and it is also a right roof $A \to W' \leftarrow B$, with quasi-isomorphisms as the arrows that point back.
2. For $f\colon A \to B$ in $\mathsf{K}(\mathcal{A})$ these are equivalent: $Q(f) = 0$; there is a quasi-isomorphism $s$ with $fs = 0$; there is a quasi-isomorphism $t$ with $tf = 0$; $f$ factors through an acyclic complex.
3. The functors $H^i$ are defined on $\mathsf{D}(\mathcal{A})$. A morphism is an isomorphism exactly when all $H^i$ of it are, and $Q(X) = 0$ exactly when $X$ is acyclic.
:::

::: proof
*Part 1.* The first half is @thm:tria-fractions. For the second half use $\mathcal{A}^{\mathrm{op}}$. We have $\mathsf{K}(\mathcal{A})^{\mathrm{op}} \cong \mathsf{K}(\mathcal{A}^{\mathrm{op}})$, where $X$ goes to the complex with $X^{-i}$ in degree $i$, and acyclic complexes correspond to acyclic complexes. So the quasi-isomorphisms of $\mathsf{K}(\mathcal{A})$ also satisfy the conditions of @def:tria-calculus with all arrows reversed. Both constructions give the localization at the same morphisms.

*Part 2.* The first three are equivalent by @thm:tria-fractions, applied to $\mathcal{A}$ and to $\mathcal{A}^{\mathrm{op}}$. If $fs = 0$, put $s$ into a distinguished triangle $W \xrightarrow{s} A \to N \to W[1]$. Then $N$ is acyclic, and $f$ factors through $N$ by @prop:tria-long-exact. If $f$ factors through an acyclic $N$, then $Q(f)$ factors through $Q(N) = 0$.

*Part 3.* $H^i$ sends quasi-isomorphisms to isomorphisms, so it factors through $Q$. If all $H^i(Q(f)Q(s)^{-1})$ are isomorphisms, then all $H^i(f)$ are, so $Q(f)$ is an isomorphism. The last statement is @prop:tria-verdier-kernel for the thick subcategory $\mathcal{N}$.
:::

::: lean prop:dcat-roofs
:::

Part 3 needs a morphism. Two complexes with isomorphic cohomology need not be isomorphic, because there may be no morphism that induces the isomorphisms.

## Triangles

::: theorem thm:dcat-triangulated (The derived category is triangulated)
$\mathsf{D}(\mathcal{A})$ is a triangulated category, and $Q$ is a triangulated functor. Let $0 \to A \xrightarrow{f} B \xrightarrow{g} C \to 0$ be a short exact sequence of complexes, and let $\varphi\colon \operatorname{cone}(f) \to C$ and $\pi\colon \operatorname{cone}(f) \to A[1]$ be the morphisms $(a, b) \mapsto gb$ and $(a, b) \mapsto a$. Then
$$ A \xrightarrow{f} B \xrightarrow{g} C \xrightarrow{h} A[1], \qquad h = Q(\pi)Q(\varphi)^{-1} , $$ {#eq:dcat-triangle}
is a distinguished triangle, natural in the sequence. On cohomology $H^i(h) = -\delta$.
:::

::: proof
The first sentence is @thm:tria-verdier-quotient, with the triangulated category $\mathsf{K}(\mathcal{A})$ of @thm:tria-homotopy-category.

The triangle $A \xrightarrow{f} B \xrightarrow{\iota} \operatorname{cone}(f) \xrightarrow{\pi} A[1]$ is distinguished in $\mathsf{K}(\mathcal{A})$, so its image is distinguished. By @prop:lexh-ses-cone, $\varphi$ is a quasi-isomorphism, and $\varphi\iota = g$. So $(1, 1, Q(\varphi))$ is an isomorphism from this image to @eq:dcat-triangle. A morphism of short exact sequences gives a morphism of the cones that commutes with $\varphi$ and $\pi$, so $h$ is natural. By @eq:lexh-sign, $H^i(h) = H^i(\pi)H^i(\varphi)^{-1} = -\delta$.
:::

::: lean thm:dcat-triangulated
:::

In $\mathsf{K}(\mathcal{A})$ a short exact sequence gives a triangle if it is split in each degree, but not in general. Now every short exact sequence does. For one complex $X$, @prop:chcx-truncation gives the *truncation triangle*
$$ \tau^{\le n}X \to X \to \tau^{\ge n+1}X \to (\tau^{\le n}X)[1] . $$ {#eq:dcat-truncation}
The truncations send quasi-isomorphisms to quasi-isomorphisms, so they are functors on $\mathsf{D}(\mathcal{A})$, and @eq:dcat-truncation is natural. In particular each object of $\mathsf{D}^+(\mathcal{A})$ is isomorphic to a complex that is bounded below, namely to $\tau^{\ge n}X$ for a small $n$. The same holds for $\mathsf{D}^-(\mathcal{A})$ and $\mathsf{D}^b(\mathcal{A})$.

For modules we also need infinite sums.

::: lemma lem:dcat-coproducts (Direct sums) {lean="none: the proof is long and is left to a later pass"}
The direct sum of a family of complexes of $R$-modules is the coproduct in $\mathsf{D}(R)$, and the product of complexes is the product there.
:::

::: proof
Let $X = \bigoplus X_j$ with the inclusions $u_j$, and let $f_j\colon X_j \to Y$ be the roofs $X_j \xleftarrow{s_j} W_j \xrightarrow{g_j} Y$. Direct sums of modules are exact, so $\bigoplus s_j$ is a quasi-isomorphism. The roof $X \leftarrow \bigoplus W_j \to Y$ restricts to $f_j$ for every $j$. Now let $f\colon X \to Y$ satisfy $fu_j = 0$ for all $j$. Write it as a right roof $X \xrightarrow{g} Y' \leftarrow Y$. Then $Q(gu_j) = 0$, and there are quasi-isomorphisms $t_j\colon V_j \to X_j$ with $gu_jt_j = 0$. So $g \circ \bigoplus t_j = 0$, and $Q(g) = 0$. The proof for products is the same with all arrows reversed, since products of modules are exact.
:::

## Are the morphisms a set?

The roofs from $A$ to $B$ use all quasi-isomorphisms $W \to A$, and these do not form a set. So nothing in the construction says that the morphisms $A \to B$ of $\mathsf{D}(\mathcal{A})$ form a set. For a general $\mathcal{A}$ we assume it, as in @def:tria-calculus. In the cases of this volume it is true. The next two sections show that $\operatorname{Hom}(A, B)$ is a set if $B$ is in $\mathsf{D}^+(\mathcal{A})$ and $\mathcal{A}$ has enough injectives. @sec:dcat-unbounded gives the same for all complexes of modules. The tool is always the following proposition.

::: proposition prop:dcat-hom (When no roof is needed)
Let $P$ be a complex with $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, N) = 0$ for every acyclic $N$. Then for every complex $X$
$$ Q\colon \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, X) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(P, X) $$ {#eq:dcat-hom}
is bijective. In the same way, if $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(N, I) = 0$ for every acyclic $N$, then $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(X, I) \to \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(X, I)$ is bijective.
:::

::: proof
Let $s\colon W \to P$ be a quasi-isomorphism with the cone $N$. The map $P \to N$ is $0$, so $1_P$ lifts to a $u\colon P \to W$ with $su = 1$ in $\mathsf{K}(\mathcal{A})$ (@prop:tria-long-exact). A roof $(s, f)$ from $P$ to $X$ is then $Q(f)Q(s)^{-1} = Q(f)Q(u) = Q(fu)$, so $Q$ is onto. If $Q(f) = 0$, then $fs = 0$ for some such $s$, and $f = fsu = 0$. The second statement is the first one for $\mathcal{A}^{\mathrm{op}}$.
:::

::: lean prop:dcat-hom
:::

::: check chk:dcat-definition
1. Let $f\colon A \to B$ be a mono of complexes. Which object is the third one in the triangle on $Q(f)$?
2. When is the third morphism in the truncation triangle of $X$ equal to $0$ on cohomology?
3. Let $\mathcal{A}$ be the vector spaces over a field. Show that $\mathsf{K}(\mathcal{A}) \to \mathsf{D}(\mathcal{A})$ is an equivalence.
:::
