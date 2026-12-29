---
title: Solutions
---

## Check yourself

::: answer chk:gira-sums
1. The parts are $f^{-1}(\{a\}) = \{1, 2\}$ and $f^{-1}(\{b, c\}) = \{3, 4\}$, and $\{1, 2, 3, 4\}$ is their sum.
2. The pullback of $\iota_1$ is the set of the pairs $(m, n)$ with $(2m, 0) = (n, 0)$, which is a copy of $\mathbb{Z}$, indexed by $m$. The pullback of $\iota_2$ is $0$. Their sum is $\mathbb{Z}$, so this map splits its domain. It factors through $\iota_1$, and only maps that do not factor through a summand, like the diagonal, show the fault.
3. The initial sheaf has $0(U) = \varnothing$ for each nonempty $U$ and one element at $\varnothing$, by the sheaf condition for the empty cover. A map $F \to 0$ gives a function $F(U) \to \varnothing$, so $F(U)$ is empty for each nonempty $U$, and $F$ is initial.
:::

::: answer chk:gira-quotients
1. The kernel pair is $\{(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)\}$.
2. No. It contains $(1, 2)$ but not $(2, 1)$, so it is not symmetric.
3. Yes. The relation $x - y \in \mathbb{Z}$ is the kernel pair of $\mathbb{R} \to \mathbb{R}/\mathbb{Z}$. As a subspace of $\mathbb{R} \times \mathbb{R}$, this kernel pair is the union of the closed lines $y = x + n$, and each line is open in it, since $\mathbb{Z}$ is discrete in $\mathbb{R}$. So it is homeomorphic to $\mathbb{R} \times \mathbb{Z}_d$.
4. On $V_-$ we have $s_2^- = -s_2^+ = -s_1^- = s_1^+$, and on $V_+$ we have $s_1^+ = s_2^+ \ne s_2^-$. So $W = V_-$.
:::

::: answer chk:gira-generators
1. If $f \ne g \colon X \to Y$, then $f(x) \ne g(x)$ for some $x$, and the map $1 \to X$ at $x$ separates $f$ and $g$. The set $\{\varnothing\}$ does not generate. For $X \ne \varnothing$, two different maps $X \to Y$ agree after the only map $\varnothing \to X$.
2. The sum $A$ has one copy of $\mathsf{y}(V)$ and one copy of $\mathsf{y}(E)$. The sum $B$ has two copies of $\mathsf{y}(V)$, one for each end of the loop.
3. Every set, even $\varnothing$. In a poset there are no two different parallel arrows, so the condition of @def:gira-generating-set holds vacuously.
:::

::: answer chk:gira-site
1. A sieve on $d$ in $\mathcal{C}_{\mathcal{G}}$ consists of arrows whose domains lie in $\mathcal{G}$. The pullback $d \times_c \operatorname{dom} f$ is an object of $\mathcal{E}$, and it need not be in $\mathcal{G}$.
2. The site must be small for sheaves on it to be defined as in Chapter 3, and the sums over the pairs $(A, a)$ must exist. For the class of all sets, $\mathcal{C}_{\mathcal{G}}$ is $\mathsf{Set}$, which is not small, and the pairs $(A, a)$ with $a \colon A \to X$ form a proper class, which has no sum in $\mathsf{Set}$.
3. $\Phi(X)(1)$ is the set of the fixed points of $\sigma$ in $X$, which is the point $1$, so it has one element. $\Phi(X)(\mathbb{Z}/2)$ is $X$, with three elements. As in @ex:gira-two-site, $\Phi(X)(1)$ is the set of the fixed points of $\sigma$ on $\Phi(X)(\mathbb{Z}/2)$.
:::

::: answer chk:gira-equivalence
1. There is one pair $(c, *)$ for each $c \in \mathcal{G}$, so $A = \coprod_{c \in \mathcal{G}} c$. The terminal sheaf is $\Phi(1)$, so $L F \cong L \Phi(1) \cong 1$, the terminal object of $\mathcal{E}$.
2. Twice. When $D$ is initial, the empty sieve covers $D$, and $F(D)$ has exactly one element because $F$ is a sheaf. At the end, $x$ and $x'$ agree on a covering sieve, and they are equal because $F$ is separated.
3. A pullback of two maps between objects of $\mathcal{G}_1 \setminus \mathcal{G}_0$ need not lie in $\mathcal{G}_1$. Each step adds new objects with new pullbacks, and only the union is closed under pullbacks.
:::

::: answer chk:gira-uses
1. The limit of any diagram of sets with one element is a set with one element, also for the empty diagram. So $H$ sends colimits to limits, and $H \cong \mathcal{E}(-, T)$ for an object $T$. Then $\mathcal{E}(X, T)$ has one element for each $X$, so $T$ is terminal.
2. No. A left adjoint preserves sums, but $(1 \sqcup 1) \times (1 \sqcup 1)$ has four elements and $(1 \times 1) \sqcup (1 \times 1)$ has two.
3. Here $F = 1 \sqcup 1$, and $\mathsf{Sh}(S^1)/F \simeq \mathsf{Sh}(S^1 \sqcup S^1) \simeq \mathsf{Sh}(S^1) \times \mathsf{Sh}(S^1)$. A sheaf over $F$ is a pair of sheaves on the circle.
:::

::: answer chk:gira-localic
1. A subterminal sheaf $U$ has at most one element at each stage. Let $W$ be the union of the open sets $V$ with $U(V)$ nonempty. By the sheaf condition $U(W)$ is nonempty, and $U = \mathsf{y}(W)$. So the subterminal objects are the sheaves $\mathsf{y}(W)$, and $\operatorname{Sub}(1) \cong \mathsf{Open}(X)$.
2. There are three: $\varnothing \to \varnothing$, $\varnothing \to 1$ and $1 \to 1$. They match the open sets $\varnothing$, $\{1\}$ and $S$. There is no map $1 \to \varnothing$.
3. A subpresheaf of $1$ is a down-set of $P$. There are five: $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $P$.
:::

::: answer chk:gira-non-examples
1. (G2) fails. The trivial group is a zero object, and by @exr:gira-zero-object stable sums would make each finite group trivial. Countable sums also fail to exist, as in part 4 of @prop:gira-non-examples.
2. The map $e$ is one to one, so its kernel pair is the diagonal $\{(a, a), (b, b)\}$.
3. No. The empty family has no sum, since there is no initial object, so (G2) fails. (G1) fails too: the two maps $1 \to \{0, 1\}$ have no pullback, since no nonempty set maps to both points.
:::

::: solution exr:gira-kernel-four
The kernel pair is the set of the pairs $(i, j)$ with $q(i) = q(j)$: the $9$ pairs with $i, j \in \{1, 2, 3\}$ and the pair $(4, 4)$, $10$ pairs in all. It is an equivalence relation with the classes $\{1, 2, 3\}$ and $\{4\}$. A function out of $\{1, 2, 3, 4\}$ coequalizes the two projections exactly when it is constant on each class, so it factors in one way through $q$. Thus $q$ is a coequalizer.
:::

::: solution exr:gira-pointed
The monos of pointed sets are the injective maps, and the injections into $X \vee Y$ are injective. Their pullback is the set of the pairs $(x, y)$ with the same image in $X \vee Y$. Only the base points meet, so the pullback is $\{*\}$, a zero object, which is initial.

The sum $1 \vee 1$ is $1$, with both injections equal to $1_1$. Let $X = \{*, x\}$. The pullback of each injection along $X \to 1$ is $X$. If sums were stable, $X$ would be the sum $X \vee X$ with both injections $1_X$. But $X \vee X$ has three elements, and the map $X \vee X \to X$ that is $1_X$ on both summands is not a bijection.
:::

::: solution exr:gira-preorder
In a preorder there is at most one arrow between two objects, so the two injections are one arrow $\iota$. It is a mono by (G2). The pullback of a mono along itself is its domain, with the identities. So the pullback of $\iota_1$ and $\iota_2$ is $1$, and by disjointness $1$ is initial. Each object $X$ has a map $X \to 1$ to a strict initial object, so $X$ is initial. All objects are isomorphic, and each hom-set has one element. The functor to the category with one arrow is fully faithful and essentially surjective, so it is an equivalence (@thm:eqv-criterion).
:::

::: solution exr:gira-zero-object
Maps out of $0$ are unique, so $0$ with the two injections $1_0$ is a sum of $0$ and $0$. Let $u \colon A \to 0$. The pullback of $1_0$ along $u$ is $A$ with the projection $1_A$. By stability, $A$ is a sum of $A$ and $A$ with both injections $1_A$. So for any two maps $f, g \colon A \to Y$, there is a map $h$ with $h = h 1_A = f$ and $h = g$, and $f = g$. Apply this to $1_A$ and to the composite $A \to 0 \to A$. They are equal, and the composite $0 \to A \to 0$ is $1_0$, since $0$ is initial. So $A \cong 0$.
:::

::: solution exr:gira-cring
For $\mathbb{Q}$, each tensor $(a/b) \otimes (c/d)$ equals $(ac/bd) \otimes 1$, and multiplication gives an isomorphism $\mathbb{Q} \otimes \mathbb{Q} \to \mathbb{Q}$. Both injections become the identity of $\mathbb{Q}$. They are monos, but their pullback is $\mathbb{Q}$ and not the initial ring $\mathbb{Z}$. So the sum is not disjoint.

For $\mathbb{Z}/2$ and $\mathbb{Z}/3$, we have $1 \otimes 1 = 3 (1 \otimes 1) - 2 (1 \otimes 1) = 1 \otimes 3 - 2 \otimes 1 = 0$. So the sum is the zero ring. The injection $\mathbb{Z}/2 \to 0$ is not a mono: the two different maps $\mathbb{Z}[x] \to \mathbb{Z}/2$ with $x \mapsto 0$ and $x \mapsto 1$ agree after it.
:::

::: solution exr:gira-set-op
The initial object of $\mathsf{Set}^{\mathrm{op}}$ is the terminal set $1$. A map $X \to 1$ in $\mathsf{Set}^{\mathrm{op}}$ is a map $1 \to X$ of sets, which exists for each nonempty $X$. For $X = \{0, 1\}$ the object $X$ is not initial in $\mathsf{Set}^{\mathrm{op}}$, since $X$ is not terminal in $\mathsf{Set}$. So the initial object is not strict, and (G2) fails.
:::

::: solution exr:gira-groups
An internal equivalence relation is a subgroup $R \subseteq G \times G$ that is reflexive, symmetric and transitive. The set $N$ is a subgroup. For $h \in G$ and $(g, 1) \in R$, also $(h, h)(g, 1)(h^{-1}, h^{-1}) = (h g h^{-1}, 1) \in R$, so $N$ is normal. If $(a, b) \in R$, then $(a, b)(b^{-1}, b^{-1}) = (a b^{-1}, 1) \in R$, so $a b^{-1} \in N$. Conversely, if $a b^{-1} \in N$, then $(a b^{-1}, 1)(b, b) = (a, b) \in R$. So $R$ is the kernel pair of $G \to G/N$.

The trivial group is a zero object. By @exr:gira-zero-object, stable sums would make each group trivial, so (G2) fails.
:::

::: solution exr:gira-graph-generators
1. $\{\mathsf{y}(V)\}$ does not generate. Let $Y$ have two vertices $u, w$ and two edges from $u$ to $w$. The two maps $\mathsf{y}(E) \to Y$ agree on vertices, so they agree after each map from $\mathsf{y}(V)$. The set $\{\mathsf{y}(E)\}$ does not generate. The graph $\mathsf{y}(V)$ has no edge, so there is no map $\mathsf{y}(E) \to \mathsf{y}(V)$, and the two maps $\mathsf{y}(V) \to \mathsf{y}(V) \sqcup \mathsf{y}(V)$ agree after each map from $\mathsf{y}(E)$. The set $\{\mathsf{y}(V), \mathsf{y}(E)\}$ generates by @ex:gira-generators. The graph $\mathsf{y}(V) \sqcup \mathsf{y}(E)$ has an edge, so it has no map into $\mathsf{y}(V)$, and the second pair shows that it does not generate. In general, a graph with an edge fails by the second pair, and a graph with no edge fails by the first pair.
2. The arrows $s$ and $r$ give maps $\mathsf{y}(s) \colon \mathsf{y}(V) \to \mathsf{y}(E)$ and $\mathsf{y}(r) \colon \mathsf{y}(E) \to \mathsf{y}(V)$ with $\mathsf{y}(r) \mathsf{y}(s) = \mathsf{y}(r s) = 1$. Let $f a \ne g a$ for some $a \colon \mathsf{y}(V) \to X$. Then $a = (a \, \mathsf{y}(r)) \mathsf{y}(s)$, so $f a \mathsf{y}(r) \ne g a \mathsf{y}(r)$. Since the representables generate, $\{\mathsf{y}(E)\}$ generates.
3. By the Yoneda lemma, the maps $G \to X$ are the elements of $X$. If $f(x) \ne g(x)$, the map $G \to X$ at $x$ separates $f$ and $g$.
:::

::: solution exr:gira-countable
(G1): a finite limit of countable sets is a subset of a finite product of countable sets, so it is countable, and it is a limit in $\mathcal{E}$. (G3) and (G4): the quotient of a countable set is countable, so the arguments for $\mathsf{Set}$ apply. The set $\{0, 1\}$ is in $\mathcal{E}$, so the epis are the surjections, as in $\mathsf{Set}$. (G5): the point $1$ generates.

(G2) fails. Let $K$ be a sum of a family of copies of $1$ indexed by $\mathbb{R}$. If two injections $\iota_i$ and $\iota_j$ were the same point, their pullback would be $1$, which is not initial. So the injections are distinct points of $K$, and $K$ is uncountable, a contradiction.
:::

::: solution exr:gira-product
There are no arrows between $\mathcal{C}$ and $\mathcal{D}$ in $\mathcal{C} \sqcup \mathcal{D}$. So a sieve on $c \in \mathcal{C}$ is a sieve in $\mathcal{C}$. Let the covers of $c$ be $J(c)$ and those of $d \in \mathcal{D}$ be $K(d)$. The three rules hold, since each rule involves only arrows into one object. A presheaf on $\mathcal{C} \sqcup \mathcal{D}$ is a pair of presheaves, and the sheaf condition at $c$ involves only the part on $\mathcal{C}$. So $\mathsf{Sh}(\mathcal{C} \sqcup \mathcal{D}) \simeq \mathsf{Sh}(\mathcal{C}, J) \times \mathsf{Sh}(\mathcal{D}, K)$. The category $\mathcal{C} \sqcup \mathcal{D}$ is small, and a product of categories that are equivalent to these two is equivalent to their product.
:::

::: solution exr:gira-arrows
Let $U = (\varnothing \to 1)$ and $T = (1 \to 1)$. A map $U \to (A \to B)$ is an element of $B$, and a map $T \to (A \to B)$ is an element of $A$, with its image in $B$. Two different maps $(\alpha, \beta)$ and $(\alpha', \beta')$ differ at some element of $A$ or of $B$, and the corresponding map from $T$ or $U$ separates them. So $\{U, T\}$ generates.

There is one map $U \to T$ and no map $T \to U$, since there is no map $1 \to \varnothing$. So $\mathcal{C}_{\mathcal{G}}$ is the chain $U < T$. The empty sieve on $U$ does not cover, since $U$ is not initial. The sieve $\{U \to T\}$ does not cover $T$, since its part $\varnothing \to 1$ on the sources is not onto. So only the maximal sieves cover, and $\mathcal{E} \simeq \mathsf{PSh}(U < T)$. This is the dense subsite of the nonempty open sets $\{1\} < S$ of the Sierpiński space, and both give the category of maps of sets.
:::

::: solution exr:gira-graph-subterminal
The terminal graph is one vertex with one loop. Its subgraphs are $\varnothing$, the vertex $v$ without the loop, and $1$, with $\varnothing < v < 1$. Let $Y$ have one vertex and two loops, and let $f, g \colon \mathsf{y}(E) \to Y$ send the edge to the two loops. The maps from subterminal graphs into $\mathsf{y}(E)$ come from $\varnothing$ and from $v$, since $\mathsf{y}(E)$ has no loop. After such a map, $f$ and $g$ agree, since $Y$ has one vertex. So the subterminal graphs do not generate, and by @thm:gira-localic the topos of graphs is not localic.
:::

::: solution exr:gira-slice-epi
Let $h \colon (A, p h) \to (B, p)$ be a map over $X$. Maps of $\mathcal{E}/X$ are maps of $\mathcal{E}$, so an epi of $\mathcal{E}$ is an epi of $\mathcal{E}/X$. Conversely, let $h$ be an epi of $\mathcal{E}/X$, and let $u h = v h$ for $u, v \colon B \to Y$. The maps $(u, p), (v, p) \colon B \to Y \times X$ are maps over $X$ to the projection $Y \times X \to X$. They satisfy $(u, p) h = (u h, p h) = (v h, p h) = (v, p) h$. So $(u, p) = (v, p)$, and $u = v$ after the first projection.
:::

::: solution exr:gira-colimit-generators
For an arrow $k \colon (d, y) \to (c, x)$ of the diagram, $y = x k$, so the maps $x$ form a cocone. Let $(h_{(c, x)} \colon c \to Y)$ be another cocone. Then $h_{(c, x)} k = h_{(d, x k)}$ for each $k$ of $\mathcal{C}_{\mathcal{G}}$. So $\tau(x) = h_{(c, x)}$ is a map of presheaves $\Phi(X) \to \Phi(Y)$. By part 3 of @lem:gira-restricted-yoneda, $\tau = \Phi(h)$ for exactly one $h \colon X \to Y$. That is, $h x = h_{(c, x)}$ for all $(c, x)$, with exactly one $h$. So the cocone is a colimit.
:::

::: solution exr:gira-chaus-pretopos
Finite limits are formed as in $\mathsf{Top}$ (@prop:aft-compact-complete). A finite sum is the disjoint union, which is compact Hausdorff. Its pieces are open and closed, so the pullback along a map is the disjoint union of the preimages, and sums are disjoint and stable.

An epi $e \colon K \to L$ is onto. If $y \notin e(K)$, then $e(K)$ is compact, so closed, and the Urysohn lemma gives $h \colon L \to [0, 1]$ with $h = 0$ on $e(K)$ and $h(y) = 1$. Then $h e = 0 e$, but $h \ne 0$. A continuous map from a compact space onto a Hausdorff space is closed, so $e$ is a quotient map, and $L$ is the quotient of $K$ by its kernel pair. Thus $e$ is effective. A pullback of an onto map is onto, since pullbacks are formed on points.

An internal equivalence relation $R \to K \times K$ is a mono of compact Hausdorff spaces, so a homeomorphism onto a closed subset. So $R$ is an equivalence relation that is closed in $K \times K$. By the fact in the hint, $K/R$ is compact Hausdorff, and $R$ is the kernel pair of $K \to K/R$.
:::

::: solution exr:gira-limits-direct
Let $q \colon Y \to Q$ be the quotient of $R$, once $R$ is an equivalence relation.

*$R$ is an equivalence relation.* $R_0$ contains the diagonal, so $R$ does, and $R$ is reflexive. $R_0$ is symmetric, and by induction each $R_n$ is symmetric, so $R$ is symmetric. Since $R_n$ contains the diagonal, $R_n \le R_{n+1}$. The pullback of the epi $\coprod_n R_n \to R$ along both projections of $R \times_Y R$ gives an epi from $\coprod_{n, m} R_n \times_Y R_m$ to $R \times_Y R$, by (G2) and (G4). Each piece maps into $R_k \times_Y R_k$ with $k = \max(n, m)$, and its composite lands in $R_{k+1} \le R$. By part 2 of @lem:gira-image, the composite $R \times_Y R \to Y \times Y$ factors through $R$. So $R$ is transitive.

*Coequalizer.* The map $(f, g)$ factors through $R_0 \le R$, and $q r_1 = q r_2$, so $q f = q g$. Let $h \colon Y \to Z$ with $h f = h g$. The kernel pair $K_h$ of $h$ is an equivalence relation through which $(f, g)$, $(g, f)$ and the diagonal factor. By part 3 of @lem:gira-image, $R_0 \le K_h$. By transitivity of $K_h$, each $R_n \le K_h$, and so $R \le K_h$. Thus $h$ coequalizes $R$, and $h$ factors through $q$. The factorization is unique, since $q$ is an epi.
:::

::: solution exr:gira-adjoint-sheaf
1. The map $p \colon \coprod_{f \in S} \operatorname{dom} f \to c$ is an epi, so it is a coequalizer of its kernel pair by (G4). By (G2) the kernel pair is the sum of the pullbacks $P_{f,g} = \operatorname{dom} f \times_c \operatorname{dom} g$. Let $(x_f)$ be a cocone on $S$. Cover each $P_{f,g}$ by generators $b \colon B \to P_{f, g}$. The two composites $B \to \operatorname{dom} f$ and $B \to \operatorname{dom} g$ are arrows $k, k'$ of $\mathcal{C}_{\mathcal{G}}$ with $f k = g k'$, and this arrow is in $S$. So $x_f k = x_{f k} = x_{g k'} = x_g k'$. Since the generators cover $P_{f, g}$, the family $(x_f)$ coequalizes the kernel pair, and it factors in exactly one way through $p$.
2. By part 1 and since $F$ preserves colimits, $F c$ is the colimit of the objects $F(\operatorname{dom} f)$ over $S$. So $\mathcal{D}(F c, D)$ is the limit of the sets $\mathcal{D}(F \operatorname{dom} f, D)$. An element of this limit is a matching family for $S$, and the bijection says that it has exactly one amalgamation.
3. By @thm:gira-giraud, the sheaf of part 2 is $\Phi(G D)$ for some object $G D$. For an object $X$, write $X$ as the colimit of the generators over it (@exr:gira-colimit-generators). Then $\mathcal{E}(X, G D)$ is the limit of the sets $\mathcal{E}(c, G D) \cong \mathcal{D}(F c, D)$, and this limit is $\mathcal{D}(F X, D)$, since $F$ preserves the colimit. The bijection comes from composition with the maps from the generators, so it is natural in $X$. Let $\varepsilon_D \colon F G D \to D$ correspond to the identity of $G D$. By naturality, each map $F X \to D$ is $\varepsilon_D \circ F h$ for exactly one $h \colon X \to G D$. So $(G D, \varepsilon_D)$ is a universal arrow from $F$ to $D$. By the dual of @thm:adj-universal-arrows, the objects $G D$ give a right adjoint of $F$.
:::

::: solution exr:gira-lean-disjoint
The class `CoproductDisjoint` asks for two fields. The first says that the pullback of two different injections is initial. An element $z$ of the pullback gives two elements with the same image under the injections $i$ and $j$, so $i = j$. The second says that each injection is a mono, which for types means injective.

```lean
import Mathlib.CategoryTheory.Limits.Shapes.DisjointCoproduct
import Mathlib.CategoryTheory.Limits.Types.Coproducts

open CategoryTheory Limits

universe u

/-- Each coproduct of a family of types is disjoint: the injections are
injective, and two different injections have an empty pullback. -/
example {ι : Type u} (X : ι → Type u) : CoproductDisjoint X where
  nonempty_isInitial_of_ne {c} hc {i j} hij s _ := by
    rw [Types.initial_iff_empty]
    refine ⟨fun z => hij (Cofan.eq_of_inj_apply_eq_of_isColimit hc
      (s.fst z) (s.snd z) ?_)⟩
    simpa using ConcreteCategory.congr_hom s.condition z
  mono_inj {c} hc i :=
    (mono_iff_injective _).2 (Cofan.inj_injective_of_isColimit hc i)
```

We checked this file with Lean and Mathlib on our test machine.
:::
