---
title: Exercises
---

::: exercise exr:etop-perm-classifier {level=1}
In the topos of finite sets with a permutation, find $\Omega$ and $\top$. Find the classifying map of $C_1 \rightarrowtail C_1 + C_2$, where $C_n$ is the cycle with $n$ points.
:::

::: exercise exr:etop-posets {level=1}
The category of finite posets and monotone maps has finite limits. Show that it has no subobject classifier. Use @prop:etop-balanced.
:::

::: exercise exr:etop-composite-graph {level=1}
Let $f \colon A \to B$ and $g \colon B \to C$ be maps in a topos. Let $R$ be the pullback of $\Gamma_f \rightarrowtail A \times B$ and $\Gamma_g \rightarrowtail B \times C$ over $B$. Show that the image of $R \to A \times C$ is $\Gamma_{g f}$.
:::

::: exercise exr:etop-nno-slice {level=1}
Let $I$ be a set. Show that $(I \times \mathbb{N}, \pi_1)$, with $0(i) = (i, 0)$ and $s(i, n) = (i, n + 1)$, is a natural numbers object of $\mathsf{Set}/I$.
:::

::: exercise exr:etop-poset-topos {level=2}
Let $P$ be a poset, seen as a category. Show that if $P$ is a topos, then $P$ has one element.
:::

::: exercise exr:etop-monoids {level=2}
Show that the inclusion $\mathbb{N} \to \mathbb{Z}$ is a mono and an epi in the category of monoids. Conclude that monoids have no subobject classifier.
:::

::: exercise exr:etop-omega-injective {level=2}
Show that $\Omega$ is injective in a topos: for each mono $m \colon A \rightarrowtail X$ and each $\phi \colon A \to \Omega$ there is $\psi \colon X \to \Omega$ with $\psi m = \phi$. Show the same for each $PB$.
:::

::: exercise exr:etop-embed-injective {level=2}
Show that each object of a topos has a mono into an injective object.
:::

::: exercise exr:etop-degenerate {level=2}
Let $\mathcal{E}$ be a topos with $0 \cong 1$. Show that $\mathcal{E}$ is equivalent to the category with one object and one arrow.
:::

::: exercise exr:etop-vertex-logical {level=2}
Show that the functor from finite graphs to $\mathsf{FinSet}$ that sends a graph to its set of vertices is logical.
:::

::: exercise exr:etop-subtraction {level=2}
Let $N$ be a natural numbers object in a topos. Build a map $p \colon N \to N$ with $p 0 = 0$ and $p s = 1_N$. Hint: first build $q \colon N \to N \times N$ with $q 0 = (0, 0)$ and $q s = (\pi_2, s \pi_2) q$. Then define truncated subtraction $\mathrm{sub} \colon N \times N \to N$ with $\mathrm{sub}(0, a) = a$ and $\mathrm{sub}(s k, a) = p \, \mathrm{sub}(k, a)$, and compute it in sets.
:::

::: exercise exr:etop-sub-one {level=2}
A well-pointed topos has $\operatorname{Sub}(1) = \{0, 1\}$ with $0 \neq 1$. Show that the converse fails: finite sets with an action of the group with two elements.
:::

::: exercise exr:etop-finset-etcs {level=2}
Show that $\mathsf{FinSet}$ satisfies all conditions of @def:etop-etcs but one.
:::

::: exercise exr:etop-partial-maps {level=3}
A partial map $X \rightharpoonup B$ is a subobject $U \rightarrowtail X$ with a map $U \to B$. Let $K \rightarrowtail PB \times B \times B$ be the subobject of the triples $(S, b, c)$ with $b \in S$ and $c \in S$. As for $B^A$ in @sec:etop-exponentials, let $\tilde{B} \rightarrowtail PB$ be the pullback of $\tau \colon 1 \to \Omega^{B \times B}$ along the transpose of the classifying map of $K \Rightarrow (PB \times \Delta_B)$. Show that partial maps $X \rightharpoonup B$ correspond to maps $X \to \tilde{B}$, naturally in $X$. Find $\tilde{B}$ in sets.
:::

::: exercise exr:etop-infinity {level=3}
Let $f \colon X \to X$ be an injective function and $x_0 \in X$ not in the image of $f$. Let $N_0$ be the least subset of $X$ that contains $x_0$ and is closed under $f$. Show that $N_0$, with $x_0$ and $f$, is a natural numbers object in $\mathsf{Set}$.
:::

::: exercise exr:etop-filtered-union {level=3}
Let $\mathcal{E}$ be a category and $(\mathcal{E}_i)_{i \in I}$ a nonempty family of full subcategories with union $\mathcal{E}$. Assume that each $\mathcal{E}_i$ is a topos, that any two lie in a third, and that each inclusion $\mathcal{E}_i \subseteq \mathcal{E}_j$ is logical. Show that $\mathcal{E}$ is a topos.
:::

::: exercise exr:etop-pi-partial {level=4}
This guided proof builds $\Pi_f$ from partial maps, without slices. Let $f \colon A \to B$ and $p \colon X \to A$ be maps in a topos, and let $\tilde{X}$ classify partial maps (@exr:etop-partial-maps).

1. Show that maps $Y \to \tilde{X}^A$ correspond to partial maps $Y \times A \rightharpoonup X$, naturally in $Y$.
2. For a subobject $S$ of $Z \times A$, let $\forall(S) \rightarrowtail Z$ be the pullback of $\tau \colon 1 \to \Omega^A$ along the transpose of $\chi_S$. Show that $y \colon Y \to Z$ factors through $\forall(S)$ if and only if $(y \times 1_A)^{-1}(S) = Y \times A$.
3. Put $Z = B \times \tilde{X}^A$, and let $(D, g)$ be the partial map on $Z \times A$ that the projection to $\tilde{X}^A$ carries. Let $E \rightarrowtail Z \times A$ be the subobject of the $(b, v, a)$ with $f a = b$, and $Q \rightarrowtail D$ the equalizer of $p g$ and $\pi_A$. Put $W = \forall\bigl((D \Leftrightarrow E) \wedge (D \Rightarrow Q)\bigr)$.
4. Show that maps $(Y, q) \to (W, \pi_B)$ over $B$ correspond to maps $f^*(Y, q) \to (X, p)$ over $A$. So $(W, \pi_B)$ is $\Pi_f(X, p)$.
:::

::: exercise exr:etop-lean-balanced {level=2 lean=true}
In Lean with Mathlib, prove that a category with a subobject classifier is balanced, as an instance of `CategoryTheory.Balanced`. Use `regularMonoOfMono` and `isIso_of_regularMono_of_epi`.
:::

## Talk about it

1. *Teach it.* Explain to a friend why $\mathsf{FinSet}$ is a topos and not a Grothendieck topos.
2. The axioms ask for power objects, and colimits come for free. Why is the opposite not possible?
3. Which results of this chapter hold in $\mathsf{Set}$ without the axiom of choice?
4. Project: extend `examples/F10/finitetopos` to compute $\Omega$ and $\Rightarrow$ for finite sets with a permutation.
