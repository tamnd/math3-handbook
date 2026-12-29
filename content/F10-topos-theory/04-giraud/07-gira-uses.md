---
title: First uses
---

Giraud's theorem gives two kinds of results. Some use only the five conditions, with no site. Others use a site and build a new site from it. This section gives one of each kind, and a third that combines them.

## Adjoints from colimits

The five conditions give the hypotheses of the special adjoint functor theorem (@thm:aft-special) for the opposite category. In this section $\mathcal{E}$ is a Grothendieck topos.

::: corollary cor:gira-representable (Representable functors on a topos) {lean="none: this chapter has no Lean ties"}
A functor $H \colon \mathcal{E}^{\mathrm{op}} \to \mathsf{Set}$ is representable exactly when it sends small colimits of $\mathcal{E}$ to limits of $\mathsf{Set}$.
:::

::: proof
If $H \cong \mathcal{E}(-, Y)$, then $H$ sends a colimit to a limit, by the definition of a colimit. Conversely, let $\mathcal{D} = \mathcal{E}^{\mathrm{op}}$. It is complete, since $\mathcal{E}$ has small colimits (@prop:shfs-limits-colimits). It is well-powered, since the quotients of each object of $\mathcal{E}$ form a set (part 2 of @prop:gira-well-powered). A generating set $\mathcal{G}$ of $\mathcal{E}$ is a coseparating set of $\mathcal{D}$ (@def:aft-coseparating), since a separating set in $\mathcal{E}$ is the same as a coseparating set in the opposite category. The functor $H \colon \mathcal{D} \to \mathsf{Set}$ preserves limits. By @thm:aft-special it has a left adjoint $K \colon \mathsf{Set} \to \mathcal{D}$. Then
$$ H(X) \cong \mathsf{Set}(1, H X) \cong \mathcal{D}(K 1, X) = \mathcal{E}(X, K 1) , $$
naturally in $X$. So $H$ is represented by the object $K 1$ of $\mathcal{E}$.
:::

::: corollary cor:gira-adjoint (Right adjoints exist) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{D}$ be a locally small category, and let $F \colon \mathcal{E} \to \mathcal{D}$ be a functor. Then $F$ has a right adjoint exactly when $F$ preserves small colimits.
:::

::: proof
A left adjoint preserves colimits, by the dual of @thm:adj-preserves-limits. Conversely, let $F$ preserve small colimits. Then $F^{\mathrm{op}} \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$ preserves small limits. As in the last proof, $\mathcal{E}^{\mathrm{op}}$ is complete, well-powered and has a coseparating set. By @thm:aft-special, $F^{\mathrm{op}}$ has a left adjoint $G^{\mathrm{op}}$. Then $G \colon \mathcal{D} \to \mathcal{E}$ is a right adjoint of $F$.
:::

The proof uses no site, and the right adjoint has no formula. SGA 4 proves both corollaries by another route, with the canonical topology on $\mathcal{E}$ itself [@artingrothendieckverdier1972, Exposé IV, 1.4 and 1.5]. Here is a use. Let $f \colon X \to Y$ be a map in $\mathcal{E}$. Pullback along $f$ is a functor $f^* \colon \mathcal{E}/Y \to \mathcal{E}/X$. A colimit in a slice is the colimit in $\mathcal{E}$, with the induced map to the base. So $f^*$ preserves small colimits, since colimits in $\mathcal{E}$ are stable under pullback (part 3 of @prop:shfs-limits-colimits). The slice $\mathcal{E}/X$ is a Grothendieck topos by @thm:gira-slice below. So @cor:gira-adjoint gives a right adjoint $\Pi_f$ of $f^*$, the *dependent product* along $f$. For $Y = 1$, the value of $\Pi_f$ at the projection $B \times X \to X$ is the exponential $B^X$ of @prop:shfs-exponential.

## Slices

A slice of a presheaf category is a presheaf category (@thm:pshf-slice). The same holds for sheaves, with a site of elements.

Let $(\mathcal{C}, J)$ be a small site, and let $F$ be a sheaf. An arrow $(d, y) \to (c, x)$ of $\operatorname{el} F$ is an arrow $f \colon d \to c$ with $y = x \cdot f$. So the sieves on $(c, x)$ in $\operatorname{el} F$ correspond to the sieves on $c$ in $\mathcal{C}$, and this correspondence respects pullback. Let $J_F(c, x)$ be the sieves on $(c, x)$ that correspond to sieves in $J(c)$. The three rules of @def:gtop-topology hold for $J_F$, since they hold for $J$.

::: theorem thm:gira-slice (Slices of a topos) {lean="none: Mathlib has the equivalence for presheaves as CategoryTheory.overEquivPresheafCostructuredArrow, and this chapter has no Lean ties"}
Let $F$ be a sheaf on a small site $(\mathcal{C}, J)$. The equivalence of @thm:pshf-slice restricts to an equivalence
$$ \mathsf{Sh}(\mathcal{C}, J)/F \simeq \mathsf{Sh}(\operatorname{el} F, J_F) . $$
So each slice of a Grothendieck topos is a Grothendieck topos.
:::

::: proof
Let $p \colon X \to F$ be a map of presheaves, and let $X'(c, x) = p^{-1}(x) \subseteq X(c)$ be its fibers, the presheaf on $\operatorname{el} F$ of @thm:pshf-slice. A matching family for a sieve on $(c, x)$ in $X'$ is a matching family $(z_f)$ for the corresponding sieve $S$ in $X$, with $p(z_f) = x \cdot f$ for each $f$. We show that $X$ is a sheaf exactly when $X'$ is one.

Let $X$ be a sheaf, and let $S \in J(c)$. A matching family $(z_f)$ in $X'$ has an amalgamation $z \in X(c)$. Then $p(z)$ and $x$ both amalgamate the family $(x \cdot f)$ in $F$, so $p(z) = x$, since $F$ is separated. So $z \in X'(c, x)$, and it is unique, since $X$ is separated.

Let $X'$ be a sheaf, and let $(z_f)$ be a matching family in $X$ for $S \in J(c)$. The family $(p(z_f))$ is matching in $F$, so it has an amalgamation $x \in F(c)$. Then $(z_f)$ is a matching family in $X'$ at $(c, x)$, and it has a unique amalgamation $z \in X'(c, x)$. Each amalgamation $z'$ in $X$ has $p(z') = x$, by the same argument, so $z' = z$.

So the equivalence $\mathsf{PSh}(\mathcal{C})/F \simeq \mathsf{PSh}(\operatorname{el} F)$ restricts to the full subcategories of sheaves. The category $\operatorname{el} F$ is small, since $\mathcal{C}$ is small and each $F(c)$ is a set. For a Grothendieck topos $\mathcal{E} \simeq \mathsf{Sh}(\mathcal{C}, J)$, an equivalence carries the slice over an object to the slice over its image.
:::

Giraud's theorem gives a second proof. The slice $\mathcal{E}/X$ satisfies (G1) to (G5), and the objects $c \to X$ with $c \in \mathcal{G}$ generate it. @exr:gira-slice-epi does the step for epis. The site of the second proof is the full subcategory of $\mathcal{E}/X$ on these objects, which is $\operatorname{el} \Phi(X)$.

::: example ex:gira-double-cover-slice (The slice over a double cover)
Let $X = S^1$, and let $F$ be the sheaf of sections of the double cover $p \colon E \to S^1$, $p(w) = w^2$, with $E = S^1$. An object of $\operatorname{el} F$ is a pair $(U, s)$ of an open $U$ and a continuous $s \colon U \to E$ with $p s = 1_U$. Since $p$ is a local homeomorphism, the image $s(U)$ is open in $E$, and $s$ is a homeomorphism onto it. The pair $(U, s)$ is determined by $s(U)$, and $(V, t) \to (U, s)$ exists exactly when $t(V) \subseteq s(U)$. So $\operatorname{el} F$ is the poset of the open sets $s(U)$, a full subposet of $\mathsf{Open}(E)$.

These open sets form a base of $E$, since each point has an open neighborhood on which $p$ is one to one. A sieve on $(U, s)$ covers for $J_F$ exactly when the images cover $s(U)$. By @thm:shfs-comparison for a base of $E$, we get
$$ \mathsf{Sh}(S^1)/F \simeq \mathsf{Sh}(\operatorname{el} F, J_F) \simeq \mathsf{Sh}(E) . $$
So a sheaf over $F$ is the same as a sheaf on the circle $E$, the space that runs twice around $S^1$. @fig:gira-slice shows two objects of $\operatorname{el} F$.
:::

::: figure fig:gira-slice {fig=f10-gira-slice width=0.95}
The slice over the double cover $p(w) = w^2$ of the circle. Left: an arc $U$ of $S^1$ and its two lifts $s(U)$ and $s'(U)$ in the cover $E$. The cover is drawn as a curve that runs twice around the base circle and crosses itself once. Right: the two objects $(U, s)$ and $(U, s')$ of $\operatorname{el} F$ as open sets of $E$. The program samples $U$ at $60$ points and checks that the two lifts are disjoint and that $p$ maps each lift one to one onto $U$.
:::

::: check chk:gira-uses
1. Use @cor:gira-representable to show that a Grothendieck topos has a terminal object, with the functor $H$ that sends each object to a set with one element.
2. Does the functor $X \mapsto X \times X$ from $\mathsf{Set}$ to $\mathsf{Set}$ have a right adjoint?
3. For the trivial double cover $E = S^1 \sqcup S^1$, what is $\mathsf{Sh}(S^1)/F$?
:::
