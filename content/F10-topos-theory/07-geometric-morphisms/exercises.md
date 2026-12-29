---
title: Exercises
---

::: exercise exr:gmor-constant-inverse {level=1}
Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism of Grothendieck toposes, and let $S$ be a set. Show that $f^\ast(\coprod_S 1) \cong \coprod_S 1$. Conclude that for a continuous map $h$ the inverse image $h^{-1}$ sends a constant sheaf to a constant sheaf.
:::

::: exercise exr:gmor-points-slice-set {level=1}
Let $I$ be a set. Use @prop:gmor-slice-maps and @prop:gmor-to-sets to show that the points of $\mathsf{Set}/I$ correspond to the elements of $I$, and that two different points have no transformation between them.
:::

::: exercise exr:gmor-finite-discrete {level=1}
Let $m$ and $n$ be finite sets with the discrete topology. Use @prop:gmor-frames to show that the geometric morphisms $\mathsf{Sh}(m) \to \mathsf{Sh}(n)$, up to isomorphism, correspond to the functions $m \to n$.
:::

::: exercise exr:gmor-indiscrete {level=1}
Let $X = \{p, q\}$ with the open sets $\varnothing$ and $X$ only. Show that $\mathsf{Sh}(X) \simeq \mathsf{Set}$, that $\mathsf{Sh}(X)$ has one point up to isomorphism, and that $X$ is not sober.
:::

::: exercise exr:gmor-composite {level=2}
Let $g \colon \mathcal{G} \to \mathcal{F}$ and $f \colon \mathcal{F} \to \mathcal{E}$ be geometric morphisms. Show that $g^\ast f^\ast$ and $f_\ast g_\ast$ form a geometric morphism $f g$. For a continuous $h \colon X \to Y$ and $x \in X$, show that $h$ composed with the stalk point at $x$ is the stalk point at $h(x)$, up to isomorphism.
:::

::: exercise exr:gmor-presheaf-test {level=2}
Let $\mathcal{C}$ be small, with the topology in which only maximal sieves cover. Check part 2 of @prop:gmor-enough-points for the class of the points $\operatorname{ev}_d$ directly, without part 1.
:::

::: exercise exr:gmor-finite-poset {level=2}
Let $P$ be a finite poset. Show that each filter of $P$ has a least element. Conclude that $\mathsf{Pt}(\mathsf{PSh}(P)) \simeq P^{\mathrm{op}}$.
:::

::: exercise exr:gmor-monoid-points {level=2}
Let $M = (\mathbb{N}, +)$, so that $\mathsf{PSh}(M)$ is the topos of sets with an endomap. A functor $A \colon M \to \mathsf{Set}$ is a set $T$ with the map $\sigma = A(1) \colon T \to T$.

1. Show that $A$ is flat exactly when $T \neq \varnothing$, any two elements have the form $\sigma^m z$ and $\sigma^n z$, and $\sigma^m t = \sigma^n t$ implies $m = n$.
2. Show that such a $\sigma$ is injective, and that $(T, \sigma)$ is isomorphic to $\mathbb{N}$ or to $\mathbb{Z}$ with $\sigma(k) = k + 1$.
3. Find all transformations between these two points.
:::

::: exercise exr:gmor-discrete-flat {level=2}
Let $\mathcal{C}$ be a discrete category on a set $I$. Find the flat functors $\mathcal{C} \to \mathsf{Set}$ with the filtering conditions, and compare with @exr:gmor-points-slice-set.
:::

::: exercise exr:gmor-lean-stalk {level=2 lean=true}
The stalk of the subterminal sheaf $\mathsf{y}(U)$ at $x$ is not empty exactly when $x$ lies in some open $V \subseteq U$. In Lean with Mathlib, prove `(∃ V : Opens X, x ∈ V ∧ V ≤ U) ↔ x ∈ U` for `U : Opens X`.
:::

::: exercise exr:gmor-finite-sober {level=2}
Show that a finite space is sober exactly when distinct points have distinct closures. Give a finite space that is not sober.
:::

::: exercise exr:gmor-cofinite-sober {level=2}
Let $Z$ be an infinite set with the cofinite topology, and let $Z^+ = Z \cup \{ \omega \}$ with the open sets $\varnothing$ and $U \cup \{ \omega \}$ for nonempty open $U \subseteq Z$. Show that $Z^+$ is a sober space and that $\mathsf{Sh}(Z^+) \simeq \mathsf{Sh}(Z)$.
:::

::: exercise exr:gmor-nno {level=2}
Let $f \colon \mathcal{F} \to \mathcal{E}$ be a geometric morphism of Grothendieck toposes. Show that $f^\ast$ sends a natural numbers object to a natural numbers object. Use @prop:etop-nno-grothendieck.
:::

::: exercise exr:gmor-torsor-section {level=2}
Let $T$ be a left $G$-torsor in a Grothendieck topos, and let $t \colon 1 \to T$. Show that the map $\Delta G \to T$ with the component $g \cdot t$ on the summand $g$ is an isomorphism of torsors. Pull $m$ back along $(t, 1) \colon T \to T \times T$.
:::

::: exercise exr:gmor-retracts {level=3}
Let $\mathcal{C}$ have finitely many arrows, and let $A \colon \mathcal{C} \to \mathsf{Set}$ be flat.

1. Show that $|A(d)|$ is at most the number of arrows of $\mathcal{C}$, so that $\operatorname{el}(A)$ is finite.
2. Show that $A$ is a retract of a representable functor $\mathcal{C}(c, -)$.

The test `TestRetracts` in `examples/F10/points` checks part 2 on small categories, among them the monoid $\{1, e\}$ with $e e = e$.
:::

::: exercise exr:gmor-binary-words {level=3}
Let $P$ be the binary words with the dense topology of @ex:gtop-binary-words and @def:gtop-dense. Show that the flat functors $P \to \mathsf{Set}$ are the sets of prefixes of a finite or infinite word, that none of them is continuous, and that $\mathsf{Sh}(P)$ is not trivial. So $\mathsf{Sh}(P)$ has no point.
:::

::: exercise exr:gmor-circle-conjugacy {level=3}
Let $G$ be a group.

1. Show that a $G$-torsor on an open interval has a global element.
2. Cover $S^1$ by two open arcs $U_1$ and $U_2$, whose intersection has two components $W_+$ and $W_-$. Show that the isomorphism classes of $G$-torsors on $S^1$ correspond to the conjugacy classes of $G$.
3. How many torsors are there for the trivial group, for $\mathbb{Z}/2$ and for the symmetric group $S_3$?
:::

::: exercise exr:gmor-zariski-points {level=4 source=maclanemoerdijk1992}
Take the Zariski site on $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ of @prop:gtop-zariski-basis. This exercise proves that its topos has enough points, without @thm:gmor-deligne.

1. For a local ring $L$, show that $R \mapsto \mathsf{CRing}(R, L)$ is a continuous flat functor, so a point. Use the empty cover of the zero ring.
2. For a sieve $S$ on $R$, let $F$ be the set of the $f$ with $R \to R[1/f]$ in $S$. Show that $S$ covers exactly when $F$ generates the unit ideal.
3. If $S$ does not cover, take a prime $\mathfrak{p}$ that contains $F$. Show that $R \to R_{\mathfrak{p}}$ does not factor through an arrow of $S$. Use that a finitely presented ring is compact: its maps into a filtered colimit factor through a stage, and two maps to a stage that agree in the colimit agree at a later stage.
4. Conclude with @prop:gmor-enough-points.
:::

## Talk about it

1. *Teach it.* Explain to a friend why a point of a topos goes from $\mathsf{Set}$ into the topos, and not the other way.
2. A sober space is recovered from its sheaves. What does a space that is not sober lose, and what does it gain from its topos?
3. The topos of $G$-sets has one point with $G$ as symmetries. What does this say about the difference between a topos and a space?
4. Deligne's theorem needs finite covers. Where does the proof use them, and where does $\mathrm{RO}(\mathbb{R})$ break it?
5. Project: extend `examples/F10/points` to find all points of presheaves on a finite category and their transformations.
