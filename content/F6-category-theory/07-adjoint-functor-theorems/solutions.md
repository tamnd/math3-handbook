---
title: Solutions
---

## Check yourself

::: answer chk:aft-question
1. A limit in $\mathsf{Ord}^{\mathrm{op}}$ is a least upper bound in $\mathsf{Ord}$, so the limit is $\omega$. Its legs are the morphisms $\omega \to 2$, $\omega \to 5$ and $\omega \to \omega$ of $\mathsf{Ord}^{\mathrm{op}}$, which exist since $2, 5, \omega \le \omega$. The third leg is the identity.
2. There is a morphism $k \to j$ exactly when $j \le k$. So $n$ has a morphism to every object and is initial, and $0$ receives a morphism from every object and is terminal.
3. For a family $(f(a_i))$ in the image, $\bigvee_i f(a_i) = f(\bigvee_i a_i)$, since $f$ preserves least upper bounds. So the least upper bound lies in the image.
:::

::: answer chk:aft-initial
1. The set $\{2, 3\}$ is not weakly initial: $1$ is a multiple of neither $2$ nor $3$. The set $\{1\}$ is weakly initial, and $1$ is the initial object.
2. Yes, since $(\mathbb{Z}/6, 1)$ is initial. The set $\{(\mathbb{Z}/2, 1), (\mathbb{Z}/3, 1)\}$ is not weakly initial: a homomorphism $\mathbb{Z}/2 \to \mathbb{Z}/6$ sends $1$ to an element of order at most $2$, so not to $1$. In the same way no homomorphism $\mathbb{Z}/3 \to \mathbb{Z}/6$ sends $1$ to $1$.
3. The diagram has two objects, both $P$, and the arrows of the set $\mathcal{C}(P, P)$. This is a set because $\mathcal{C}$ is locally small.
:::

::: answer chk:aft-general
1. Two objects are $(\mathbb{Z}, a \mapsto 1)$ and $(\mathbb{Z}/2, a \mapsto 1)$. The reduction $\mathbb{Z} \to \mathbb{Z}/2$ sends $1$ to $1$, so it is a morphism between them.
2. $(0 \downarrow G) = \{0, 1\}$, $(1 \downarrow G) = \{1\}$ and $(2 \downarrow G) = \{1\}$. Their least elements give $F(0) = 0$, $F(1) = 1$ and $F(2) = 1$. Indeed $F(x) \le y$ exactly when $x \le G(y)$.
3. By the proof of @lem:aft-comma-complete, a limit in $(X \downarrow G)$ is a limit in $\mathcal{D}$ of the underlying objects, with the morphism from $X$ given by the limit of the $G(A_i)$.
:::

::: answer chk:aft-free-groups
1. By @prop:aft-size-bound, $\langle T \rangle$ is finite or countably infinite. Both happen: $\langle 1 \rangle = \mathbb{Z}/2$ in $\mathbb{Z}/2$, and $\langle 1 \rangle = \mathbb{Z}$ in $\mathbb{Z}$.
2. These pairs form a proper class: for each set $x$, the group $\{x\}$ with one element is one of them. @thm:aft-general needs a set, since its proof takes a product indexed by the solution set.
3. A pair generates $\mathbb{Z}/2 \times \mathbb{Z}/2$ exactly when its two values are different and neither is zero. There are $3 \cdot 2 = 6$ such maps.
:::

::: answer chk:aft-stone-cech
1. Let $L$ be $[0, 1]$ with the point $0$ doubled, to $0'$ and $0''$, with the neighbourhoods of each copy of $0$ formed as in $[0, 1]$. It is compact, but $0'$ and $0''$ cannot be separated. Let $f, g \colon [0, 1] \to L$ be the identity, with $f(0) = 0'$ and $g(0) = 0''$. Their equalizer is $(0, 1]$, which is not closed and not compact.
2. With $D = \mathbb{N}$, the bound is $|\beta \mathbb{N}| \le 2^{2^{\aleph_0}}$. The bound is attained, but the proof of this needs more work.
3. A continuous map $f$ from the Sierpiński space to a Hausdorff space is constant. Each open set that contains $f(0)$ pulls back to an open set that contains $0$, and the only such set is the whole space. So each open set that contains $f(0)$ also contains $f(1)$, and $f(1) = f(0)$, since a Hausdorff space is $T_1$. So $\beta X$ is a point.
:::

::: answer chk:aft-special
1. The subgroups of $\mathbb{Z}/6$ are $0$, $\langle 3 \rangle$, $\langle 2 \rangle$ and $\mathbb{Z}/6$, so there are $4$ subobjects.
2. No. Each homomorphism $\mathbb{Z}/2 \to \mathbb{Z}$ is zero, since $\mathbb{Z}$ has no element of order $2$. So no $h \colon \mathbb{Z}/2 \to \mathbb{Z}$ separates the identity from the zero map.
3. Since $\mathcal{A}$ is well-powered, the index set $I$ is a set. The diagram has the objects $A_i$ and $P$ and the arrows $m_i$, so it is indexed by a small category.
:::

::: answer chk:aft-representable
1. The group $\mathbb{Z}/2$, with the universal element $1$: a homomorphism $\mathbb{Z}/2 \to G$ is an element $a$ with $a^2 = 1$.
2. Yes. A map $\{0, 1\} \to X$ is a pair of points, so $X \times X \cong \mathsf{Set}(\{0, 1\}, X)$, naturally in $X$. The set $\{0, 1\}$ represents it, and it preserves limits by @thm:lim-hom-preserves.
3. It does not preserve products. In $\mathbb{Z}/2 \times \mathbb{Z}/2$ the element $(1, 0)$ has order $2$, but it is not a pair of elements of order $2$.
:::

## Exercises

::: solution exr:aft-grp-weakly-initial
Let $f \colon \{a\} \to H$ with $f(a) = h$. The subgroup $\langle h \rangle$ is cyclic, so there is an isomorphism $\varphi$ from $\mathbb{Z}/n$ or from $\mathbb{Z}$ onto $\langle h \rangle$ with $\varphi(1) = h$. Then $f$ factors as $a \mapsto 1$ followed by $\varphi$ and the inclusion into $H$. The pairs form a countable set, so they are a solution set. The pair $(\mathbb{Z}, 1)$ is initial: for each $(H, h)$ the homomorphism $k \mapsto h^k$ is the only one with $1 \mapsto h$.
:::

::: solution exr:aft-subobjects-count
The subobjects of $\mathbb{Z}/12$ are its subgroups. A cyclic group has one subgroup for each divisor of its order, so there are $6$: the subgroups of the orders $1, 2, 3, 4, 6, 12$.

For the indiscrete space $X$ with $2$ points, a subobject is a subset $A$ with a topology that contains the subspace topology, which is indiscrete. The empty set has $1$ topology, each of the $2$ singletons has $1$, and $X$ itself has $4$: the indiscrete, the discrete and the two Sierpiński topologies. So there are $7$ subobjects.
:::

::: solution exr:aft-interval-coseparator
Let $h(z) = (1 + \operatorname{Re} z)/2$. Then $h(1) = 1$ and $h(i) = 1/2$. For the second part, let $f, g \colon \{\ast\} \to [0, 1]$ take the values $0$ and $1$. Each continuous $h \colon [0, 1] \to \{0, 1\}$ is constant, since $[0, 1]$ is connected. So $h \circ f = h \circ g$, and $\{0, 1\}$ is not a coseparator.
:::

::: solution exr:aft-complete-lattice
The map $G$ preserves greatest lower bounds: $G(A \cap B) = 1$ exactly when $0 \in A$ and $0 \in B$, and the empty meet $\{0, 1\}$ goes to $1$, the top of $P$. Its left adjoint is $F(0) = \varnothing$ and $F(1) = \{0\}$, the least sets in the comma categories: $\{0\} \subseteq A$ exactly when $1 \le G(A)$.

The map $G'$ does not preserve them: $G'(\{0\} \cap \{1\}) = G'(\varnothing) = 0$, but $G'(\{0\}) = G'(\{1\}) = 1$. In @alg:aft-poset at $x = 1$, the comma category is the set of the nonempty subsets. Its greatest lower bound is $\varnothing$, and step 4 stops since $1 \not\le G'(\varnothing)$.
:::

::: solution exr:aft-initial-limit
A cone $(L, p)$ over $1_{\mathcal{C}}$ has a leg $p_X \colon L \to X$ for each $X$, with $f \circ p_Y = p_X$ for each $f \colon Y \to X$.

Let $I$ be initial, and let $p_X$ be the unique morphism $I \to X$. The cone condition holds by the uniqueness. Let $(T, t)$ be a cone. The cone condition for $p_X \colon I \to X$ gives $p_X \circ t_I = t_X$, so $t_I$ is a morphism of cones. If $u \colon T \to I$ is another, then $u = p_I \circ u = t_I$, since $p_I = 1_I$. So $(I, p)$ is a limit.

Conversely, let $(L, p)$ be a limit. The cone condition for $f = p_X \colon L \to X$ gives $p_X \circ p_L = p_X$ for all $X$. So $p_L$ and $1_L$ are both morphisms of cones from $(L, p)$ to itself, and $p_L = 1_L$. Now let $f \colon L \to X$ be any morphism. The cone condition gives $f = f \circ p_L = p_X$. So $p_X$ is the only morphism $L \to X$, and $L$ is initial.
:::

::: solution exr:aft-free-ring
Let $\kappa = \max(|T|, \aleph_0)$. Each element of the subring generated by $T$ is a finite sum of terms $\pm t_1 \cdots t_n$ with $t_i \in T$. As in @prop:aft-size-bound, there are at most $\kappa$ such terms and at most $\kappa$ finite sums of them, by @thm:crd-hessenberg and @thm:crd-union-bound.

The category $\mathsf{CRing}$ is complete: products are taken in each coordinate, and the equalizer of $f, g \colon R \to R'$ is the subring $\{ r : f(r) = g(r) \}$. The forgetful functor preserves these products and equalizers, and so all limits. A map $S \to R$ factors through the subring generated by its image, and the rings on subsets of a set of size $\max(|S|, \aleph_0)$ give a solution set. So the forgetful functor has a left adjoint. It sends $S$ to the polynomial ring $\mathbb{Z}[S]$, which has the same universal property, by @thm:adj-unique.
:::

::: solution exr:aft-monoid-complete
A product of copies of the object $\ast$ indexed by a set $I$ is a morphism set $M$ with projections $p_i$ for $i \in I$, such that $m \mapsto (p_i \circ m)_i$ is a bijection $M \to M^I$. For finite $M$ with $|M| \ge 2$ and $|I| = 2$, this would give $|M| = |M|^2$, which fails. For infinite $M$ and $|I| = |M|$, it would give $|M| = |M|^{|M|} \ge 2^{|M|}$, which contradicts @thm:cantor-power-set. Either way $M$ is not complete, as @thm:aft-freyd-preorder predicts, since $M$ is small and not a preorder.
:::

::: solution exr:aft-ab-solution-set
Some pair in $\Sigma$ is a copy $(H_0, f_0)$ of $(\mathbb{Z}, a \mapsto 1)$, with the elements of $\mathbb{Z}$ moved to $\mathbb{N}$ by a bijection. The component of $p(a)$ at $(H_0, f_0)$ has infinite order. So $p(a)$ has infinite order, and $n \mapsto n \, p(a)$ is an isomorphism $\mathbb{Z} \to \langle p(a) \rangle$. This agrees with @thm:adj-unique, since $(\mathbb{Z}, 1)$ is the free abelian group on one element.
:::

::: solution exr:aft-chaus-epi
Suppose that $f$ is not onto, and let $y \in L \setminus f(K)$. The set $f(K)$ is compact, so it is closed (@thm:tcpt-compact-closed). Since $L$ is normal, the Urysohn lemma gives $h \colon L \to [0, 1]$ with $h = 0$ on $f(K)$ and $h(y) = 1$. Let $k$ be the constant map $0$. Then $h \circ f = k \circ f$, but $h \ne k$, a contradiction.
:::

::: solution exr:aft-commuting-pairs
The relation $ab = ba$ holds in a product or a subgroup exactly when it holds in each factor or in the whole group. So $H$ preserves products and equalizers, and so all limits. A pair $(a, b)$ lies in the countable subgroup $\langle a, b \rangle$, so the commuting pairs in groups on subsets of $\mathbb{N}$ give the set of @thm:aft-representable. So $H$ is representable. The representing group is $\mathbb{Z}^2$ with the universal element $(e_1, e_2)$: for commuting $a$ and $b$, the map $(m, n) \mapsto a^m b^n$ is the only homomorphism with $e_1 \mapsto a$ and $e_2 \mapsto b$.
:::

::: solution exr:aft-weakly-terminal
A set $W$ is weakly terminal in $\mathcal{C}$ when it is weakly initial in $\mathcal{C}^{\mathrm{op}}$, and $\mathcal{C}$ is cocomplete when $\mathcal{C}^{\mathrm{op}}$ is complete. So @thm:aft-initial for $\mathcal{C}^{\mathrm{op}}$ gives the dual statement. The dual of @thm:aft-general reads: let $\mathcal{C}$ be cocomplete and $F \colon \mathcal{C} \to \mathcal{D}$ a functor. Then $F$ has a right adjoint exactly when $F$ preserves colimits and each object $Y$ of $\mathcal{D}$ has a set of morphisms $g_i \colon F(A_i) \to Y$ through which each $g \colon F(X) \to Y$ factors as $g = g_i \circ F(h)$.

For $U \colon \mathsf{Top} \to \mathsf{Set}$, $\mathsf{Top}$ is cocomplete and $U$ preserves colimits, by @thm:lim-top. Let $g \colon U(X) \to S$. Give $g(X)$ the final topology of $g$. Then $g$ is a continuous map $X \to g(X)$ followed by the inclusion $g(X) \to S$. So the spaces on the subsets of $S$, with their inclusions, form the dual solution set. The right adjoint sends $S$ to $S$ with the indiscrete topology, since each map into an indiscrete space is continuous.
:::

::: solution exr:aft-small-cocomplete
If $\mathcal{C}$ is small and cocomplete, then $\mathcal{C}^{\mathrm{op}}$ is small and complete, and so a preorder by @thm:aft-freyd-preorder. Then $\mathcal{C}$ is a preorder.

A small complete or cocomplete category is a preorder. In a preorder, limits are greatest lower bounds and colimits are least upper bounds. If each subset has a greatest lower bound, then the greatest lower bound of the upper bounds of $S$ is a least upper bound of $S$, and conversely. So complete and cocomplete agree. Identify isomorphic objects to obtain an equivalent poset, which is a complete lattice by @prop:lim-complete-lattice.
:::

::: solution exr:aft-haus-reflective
A product of Hausdorff spaces is Hausdorff, as in the proof of @prop:aft-compact-complete, and a subspace of a Hausdorff space is Hausdorff. So the products and the equalizers of $\mathsf{Top}$ of Hausdorff spaces lie in $\mathsf{Haus}$. By @thm:lim-products-equalizers, $\mathsf{Haus}$ is complete, and the inclusion preserves limits. A map $f \colon X \to Y$ into a Hausdorff space factors through $f(X)$ with the subspace topology, a Hausdorff space with at most $|X|$ points. So the Hausdorff spaces on subsets of $X$ give a solution set, and @thm:aft-general applies.

For the line $L$ with two origins $0'$ and $0''$, let $q \colon L \to \mathbb{R}$ identify them. Let $f \colon L \to Y$ with $Y$ Hausdorff. The sequence $1/n$ converges to both $0'$ and $0''$, so $f(1/n)$ converges to $f(0')$ and to $f(0'')$. Limits are unique in a Hausdorff space, so $f(0') = f(0'')$, and $f = \bar f \circ q$ for exactly one map $\bar f$. The map $q$ is a quotient map, so $\bar f$ is continuous. So the reflection of $L$ is $\mathbb{R}$.
:::

::: solution exr:aft-ab-coseparator
If $a$ has order $n$, send $a$ to $1/n$; if $a$ has infinite order, send $a$ to $1/2$. This gives $\varphi \colon \langle a \rangle \to \mathbb{Q}/\mathbb{Z}$ with $\varphi(a) \ne 0$. Consider the pairs $(B, \psi)$ of a subgroup $B \supseteq \langle a \rangle$ and an extension $\psi$ of $\varphi$, ordered by extension. A chain has its union as an upper bound, so Zorn's lemma gives a maximal pair $(B, \psi)$.

Suppose that $x \in A \setminus B$. If no multiple $k x$ with $k \ge 1$ lies in $B$, extend $\psi$ by $\psi(b + kx) = \psi(b)$. Otherwise let $n \ge 1$ be the least with $n x \in B$, choose $c$ with $n c = \psi(n x)$, and put $\psi(b + kx) = \psi(b) + k c$. If $b + kx = b' + k'x$, then $(k - k') x \in B$, so $n$ divides $k - k'$. Then $\psi(b' - b) = \psi((k - k') x) = ((k - k')/n) \, n c = (k - k') c$, so the extension is well defined. Both cases contradict the maximality, so $B = A$.

Now let $f \ne g \colon X \to A$, with $a = f(y) - g(y) \ne 0$. The extension $\psi$ of $\varphi$ has $\psi(f(y)) - \psi(g(y)) = \psi(a) \ne 0$. So $\mathbb{Q}/\mathbb{Z}$ is a coseparator. The category $\mathsf{Ab}$ is complete, it is well-powered since its subobjects are subgroups, and its forgetful functor preserves limits. So @thm:aft-special gives a left adjoint.
:::

::: solution exr:aft-cocomplete
The limits of $\mathcal{A}^J$ are computed at each object of $J$, since a cone over a diagram of functors is a family of cones, one at each $j$. So $\mathcal{A}^J$ is complete. Since $\Delta(L)(j) = L$ for each $j$, $\Delta$ sends a limit to a family of limits, so it preserves limits. By @thm:aft-special, $\Delta$ has a left adjoint $\operatorname{colim}$. The bijection $\mathcal{A}(\operatorname{colim} D, X) \cong \mathcal{A}^J(D, \Delta X)$ says that $\operatorname{colim} D$ is a colimit of $D$. So $\mathcal{A}$ is cocomplete.

For $\mathsf{CHaus}$, with the coseparator $[0, 1]$, all colimits exist. A coproduct of the points indexed by a set $I$ is an object $K$ with $\mathsf{CHaus}(K, Y) \cong Y^I$. The maps $I \to Y$ are the continuous maps from the discrete space $I$, so $K = \beta I$. For infinite $I$, this is not the coproduct $I$ in $\mathsf{Top}$, which is not compact.
:::

::: solution exr:aft-regular-open
Let $C_n = \{x : x_n = 1\}$. A basic open set fixes finitely many coordinates, so it is a finite intersection of sets $C_n$ and their complements. Each of these is clopen, and so regular. In $\operatorname{RO}(C)$ the meet of two regular open sets is their intersection, and the complement of a clopen set is its set complement. So each basic open set lies in the complete subalgebra generated by the $C_n$. A regular open set $V$ is the union of the basic open sets inside it, and so it is their join, the interior of the closure of this union. So the $C_n$ generate.

There are countably many basic open sets, and each regular open set is determined by the basic open sets inside it. So $|\operatorname{RO}(C)| \le 2^{\aleph_0}$. For the other bound, let $D_n$ be the basic open set of the $x$ with $x_0 = \dots = x_{n-1} = 0$ and $x_n = 1$. These sets are clopen and pairwise disjoint. For $A \subseteq \mathbb{N}$, let $V_A$ be the join of the $D_n$ with $n \in A$. Since $D_m$ is clopen and disjoint from the other $D_n$, $V_A \cap D_m$ is $D_m$ for $m \in A$ and empty otherwise. So $A \mapsto V_A$ is one to one, and $|\operatorname{RO}(C)| = 2^{\aleph_0}$.

A free complete Boolean algebra on $\mathbb{N}$ would map onto $\operatorname{RO}(C)$, as in @sec:aft-question, so it would have at least $2^{\aleph_0}$ elements. This is no contradiction. @thm:aft-gaifman-hales gives countably generated complete Boolean algebras of every size, and a free one would map onto all of them.
:::

::: solution exr:aft-compute
1. The divisors are $1, 2, 3, 4, 6, 12$ for $Q$ and $1, 2, 3, 6$ for $P$. The map is $G = (1, 2, 3, 2, 6, 6)$. The greatest lower bound by divisibility is the greatest common divisor, and $\gcd(\gcd(a, b), 6) = \gcd(\gcd(a, 6), \gcd(b, 6))$. The empty greatest lower bound $12$ goes to $6$, the top of $P$. So `PreservesMeets` returns true. The programs store the elements of a poset by their indices $0, 1, \dots$ in this list, so they hold $G$ as $(0, 1, 2, 1, 3, 3)$.
2. For $x \mid 6$, $x$ divides $\gcd(y, 6)$ exactly when $x$ divides $y$. So the comma category of $x$ is the set of multiples of $x$ in $Q$, and its greatest lower bound is $x$. Thus $F(x) = x$, the inclusion of $P$ into $Q$. In the indices of the programs, both `LeftAdjoint` and `galois.LeftAdjoint` return $(0, 1, 2, 4)$.
3. The first list has the $17$ cyclic subgroups of $S_4$: the trivial group, $9$ of order $2$, $4$ of order $3$ and $3$ of order $4$. The second list has all $30$ subgroups of $S_4$, since each of them is generated by two elements. Of the $576$ maps, $216$ generate $S_4$.
:::

::: solution exr:aft-lean
The first statement is the general adjoint functor theorem. The second is its converse, which takes the unit as a solution set with one element:

```lean
import Mathlib.CategoryTheory.Adjunction.AdjointFunctorTheorems
open CategoryTheory Limits

universe v u u'

example {C : Type u} [Category.{v} C] {D : Type u'} [Category.{v} D]
    [HasLimits D] (G : D ⥤ C) [PreservesLimits G]
    (hG : SolutionSetCondition.{v} G) : G.IsRightAdjoint :=
  isRightAdjoint_of_preservesLimits_of_solutionSetCondition G hG

example {C : Type u} [Category.{v} C] {D : Type u'} [Category.{v} D]
    (G : D ⥤ C) [G.IsRightAdjoint] : SolutionSetCondition.{v} G :=
  solutionSetCondition_of_isRightAdjoint G
```

The theorem also needs `LocallySmall.{v} D`, which Lean finds as the instance `locallySmall_self`, since the morphisms of `D` lie in `Type v`.
:::
