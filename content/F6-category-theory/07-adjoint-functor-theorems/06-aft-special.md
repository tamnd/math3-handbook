---
title: The special adjoint functor theorem
---

The solution set condition depends on the functor $G$, and each new functor needs a new bound on size. The special adjoint functor theorem replaces it by two conditions on the category $\mathcal{D}$ only. The first bounds the subobjects of each object, and the second asks for a set of objects that tells morphisms apart.

## Subobjects

::: definition def:aft-subobject (Subobject)
Let $X$ be an object of a category $\mathcal{C}$. Two [[monomorphism|monomorphisms]] $m \colon A \to X$ and $m' \colon A' \to X$ are equivalent when $m = m' \circ u$ for an isomorphism $u \colon A \to A'$. A **subobject** of $X$ is an equivalence class of monomorphisms into $X$. We write $\operatorname{Sub}(X)$ for the subobjects of $X$, and $[m] \le [m']$ when $m = m' \circ u$ for some morphism $u$.
:::

::: lean def:aft-subobject
:::

The morphism $u$ in $m = m' \circ u$ is unique, since $m'$ is a monomorphism, and it is a monomorphism, since $m$ is one. If $[m] \le [m']$ and $[m'] \le [m]$, then $m = m' \circ u$ and $m' = m \circ u'$, so $m \circ u' \circ u = m$ and $u' \circ u = 1$, and in the same way $u \circ u' = 1$. So $\le$ is a partial order on $\operatorname{Sub}(X)$. Four instances follow.

1. In $\mathsf{Set}$, the monomorphisms are the one to one maps (@thm:cat-mono-concrete). Two of them are equivalent exactly when they have the same image. So $\operatorname{Sub}(X)$ is the set of the subsets of $X$, ordered by inclusion. @fig:aft-subobjects shows the case $|X| = 3$.
2. In $\mathsf{Grp}$, the monomorphisms are the one to one homomorphisms, and $\operatorname{Sub}(G)$ is the set of the subgroups of $G$.
3. In $\mathsf{Top}$, the monomorphisms are the one to one continuous maps. A subobject of $X$ is a subset $A$ with a topology that contains the subspace topology. It need not be the subspace topology: the identity map from a discrete space to an indiscrete one is a monomorphism.
4. In $\mathsf{CHaus}$, a monomorphism $m \colon A \to K$ is one to one, as the maps from the space with one point show. The image of a closed subset of $A$ is compact, and so closed in $K$ by @thm:tcpt-compact-closed. So $m$ is a homeomorphism onto a closed subset, and $\operatorname{Sub}(K)$ is the set of the closed subsets of $K$.

::: figure fig:aft-subobjects {fig=f6-aft-subobjects width=0.9}
The subobjects of a set with $3$ elements are its $8$ subsets. A monomorphism into $X = \{1, 2, 3\}$ in $\mathsf{Set}$ is a one to one map $m \colon \{1, \dots, k\} \to X$, and two of them give the same subobject when they differ by a bijection of $\{1, \dots, k\}$. Left: the two monomorphisms from a set with $2$ elements onto the subset $\{1, 3\}$, which differ by the swap of $1$ and $2$. Right: the $8$ subsets of $X$ by their Hasse diagram, each with the number $k!$ of monomorphisms $\{1, \dots, k\} \to X$ that have it as their image. The program lists the $16$ one to one maps $\{1, \dots, k\} \to X$ for $k \le 3$, and sorts them by the relation $m' = m \circ \sigma$ for a bijection $\sigma$. It checks that there are $8$ classes, that the images of the classes are the $8$ subsets, and that the class of a subset with $k$ elements has $k!$ members.
:::

An equivalence class can be a proper class, since $A$ can be replaced by any isomorphic object. So $\operatorname{Sub}(X)$ is a priori a class of classes. In the four instances above it is in bijection with a set.

::: definition def:aft-well-powered (Well-powered category)
A category $\mathcal{C}$ is **well-powered** when, for each object $X$, there is a set of monomorphisms into $X$ that contains a member of each subobject of $X$.
:::

::: lean def:aft-well-powered
:::

The four categories above are well-powered: the subsets of $X$, the subgroups of $G$, the subsets of $X$ with a topology, and the closed subsets of $K$ each form a set. So are the categories of rings, of modules and of vector spaces. The category $\mathsf{Ord}^{\mathrm{op}}$ is not. Each morphism of a preorder is a monomorphism, and isomorphic ordinals are equal, so the subobjects of $\alpha$ in $\mathsf{Ord}^{\mathrm{op}}$ are the ordinals $\beta \ge \alpha$. These form a proper class.

## Coseparating sets

::: definition def:aft-coseparating (Coseparating set)
A set $Q$ of objects of a category $\mathcal{C}$ is a **coseparating set** when, for each pair of different morphisms $f, g \colon X \to Y$, there are $q \in Q$ and $h \colon Y \to q$ with $h \circ f \ne h \circ g$. An object $q$ is a **coseparator** when $\{q\}$ is a coseparating set.
:::

::: lean def:aft-coseparating
:::

Three instances follow.

1. In $\mathsf{Set}$, the set $\{0, 1\}$ is a coseparator. If $f(x) \ne g(x)$, let $h \colon Y \to \{0, 1\}$ send $f(x)$ to $1$ and all other points to $0$. Then $h(f(x)) = 1$ and $h(g(x)) = 0$.
2. In the category $\mathsf{Vect}_K$ of [[vector-space|vector spaces]] over a field $K$, the space $K$ is a coseparator. If $f(v) \ne g(v)$, let $w = f(v) - g(v) \ne 0$. Extend $\{w\}$ to a basis of $Y$, and let $h$ be the [[linear-functional|linear functional]] with $h(w) = 1$ and $h = 0$ on the other basis vectors. Then $h(f(v)) - h(g(v)) = 1$.
3. In $\mathsf{CHaus}$, the interval $[0, 1]$ is a coseparator. If $f(x) \ne g(x)$ in $Y$, the closed sets $\{f(x)\}$ and $\{g(x)\}$ are disjoint, and $Y$ is normal by @thm:sax-compact-normal. The Urysohn lemma (@thm:ury-urysohn) gives a continuous $h \colon Y \to [0, 1]$ with $h(f(x)) = 0$ and $h(g(x)) = 1$. @fig:aft-coseparator shows a case where $h$ can be written down.

::: figure fig:aft-coseparator {fig=f6-aft-coseparator width=0.9}
A map into $[0, 1]$ that separates two maps of compact Hausdorff spaces. The maps $f(t) = e^{i \pi t}$ and $g(t) = e^{-i \pi t}$ from $[0, 1]$ to the circle $S^1$ are different: $f$ runs along the upper half of the circle and $g$ along the lower half, from $1$ to $-1$. Left: the two paths on the circle. Right: the composites with $h(z) = (1 + \operatorname{Im} z)/2$ and with $k(z) = (1 + \operatorname{Re} z)/2$, two continuous maps $S^1 \to [0, 1]$. The composites $h \circ f$ and $h \circ g$ are different, so $h$ separates $f$ and $g$, but $k \circ f = k \circ g$. The program samples $t$ at $201$ points. It checks that $h \circ f$ and $h \circ g$ differ at each $t$ strictly between $0$ and $1$, that $k \circ f = k \circ g$ at each $t$, and that all values lie in $[0, 1]$.
:::

Not every complete category has a coseparating set.

::: proposition prop:aft-grp-no-coseparator (Groups have no coseparating set) {lean="none: the proof needs simple groups of every large cardinality, and Mathlib proves that alternating groups are simple only on finite sets"}
The category $\mathsf{Grp}$ has no coseparating set.
:::

::: proof
Let $Q$ be a set of groups, and let $\kappa$ be an infinite cardinal with $\kappa > |q|$ for all $q \in Q$. Let $S$ be a set with $|S| = \kappa$, and let $A$ be the group of the even permutations of $S$ that move only finitely many points. For each finite $F \subseteq S$, let $A_F \le A$ be the even permutations that move only points of $F$, a copy of the [[alternating-group|alternating group]] on $|F|$ points.

The group $A$ is [[simple-group|simple]]. Let $N \ne 1$ be a normal subgroup, and let $\sigma \in N$, $\sigma \ne 1$, with $\sigma \in A_{F_0}$. For each finite $F \supseteq F_0$ with $|F| \ge 5$, the group $N \cap A_F$ is normal in $A_F$ and contains $\sigma$, so $N \cap A_F = A_F$ by @thm:alt-an-simple. Each element of $A$ lies in such an $A_F$, so $N = A$.

Fix two points $b \ne c$ of $S$. The $3$-cycles $(a \ b \ c)$ with $a \notin \{b, c\}$ are $\kappa$ different elements of $A$, so $|A| \ge \kappa$. Let $f = 1_A$ and let $g \colon A \to A$ send each element to $1$, so $f \ne g$. Let $h \colon A \to q$ with $q \in Q$. Its kernel is normal, so it is $1$ or $A$. It is not $1$, since $|A| > |q|$. So $h$ sends each element to $1$, and $h \circ f = h \circ g$. Thus $Q$ is not coseparating.
:::

So the special theorem below does not apply to $\mathsf{Grp}$, but the general theorem does, by @prop:aft-free-group. The two theorems cover different ground.

## The theorem

The proof needs one more lemma: the comma categories inherit the conditions. A functor that preserves limits preserves monomorphisms, since $m$ is a monomorphism exactly when the square with $1$, $1$, $m$, $m$ is a pullback square (@exr:lim-mono-kernel-pair).

::: lemma lem:aft-comma-special (Comma categories inherit the conditions)
Let $\mathcal{D}$ be complete and well-powered, with a coseparating set $Q$, and let $G \colon \mathcal{D} \to \mathcal{C}$ preserve limits. Let $X$ be an object of $\mathcal{C}$. Then $(X \downarrow G)$ is complete and well-powered, and the set $Q'$ of the pairs $(q, f)$ with $q \in Q$ and $f \colon X \to G(q)$ is a coseparating set of $(X \downarrow G)$.
:::

::: proof
The comma category is complete by @lem:aft-comma-complete, and its forgetful functor preserves limits, and so preserves monomorphisms. The set $Q'$ is a set, since each $\mathcal{C}(X, G(q))$ is a set.

Let $m \colon (A, a) \to (B, b)$ and $m' \colon (A', a') \to (B, b)$ be monomorphisms of $(X \downarrow G)$. Then $m$ and $m'$ are monomorphisms of $\mathcal{D}$. Suppose that they are equivalent in $\mathcal{D}$, with $m' = m \circ u$ for an isomorphism $u$. Then $G(m) \circ G(u) \circ a' = G(m') \circ a' = b = G(m) \circ a$. Since $G$ preserves monomorphisms, $G(u) \circ a' = a$. So $u$ is a morphism $(A', a') \to (A, a)$, and $u^{-1}$ is a morphism $(A, a) \to (A', a')$, since $G(u^{-1}) \circ a = a'$. So $u$ is an isomorphism of $(X \downarrow G)$, and $m$ and $m'$ are equivalent there. Now let $m_i \colon A_i \to B$ run through a set of representatives of $\operatorname{Sub}(B)$ in $\mathcal{D}$. For each $i$ there is at most one $a_i$ with $G(m_i) \circ a_i = b$, since $G(m_i)$ is a monomorphism. If $m = m_i \circ u$, then $a_i = G(u) \circ a$ is such a morphism. So the pairs $(A_i, a_i)$ that exist give a set of representatives of the subobjects of $(B, b)$, and $(X \downarrow G)$ is well-powered.

Let $h \ne k \colon (A, a) \to (B, b)$. Then $h \ne k$ in $\mathcal{D}$, so there are $q \in Q$ and $t \colon B \to q$ with $t \circ h \ne t \circ k$. Then $t$ is a morphism $(B, b) \to (q, G(t) \circ b)$, and $(q, G(t) \circ b) \in Q'$.
:::

::: lean lem:aft-comma-special
:::

::: lemma lem:aft-special-initial (Initial objects from a coseparating set)
Let $\mathcal{A}$ be a complete, well-powered category with a coseparating set $Q$. Then $\mathcal{A}$ has an initial object.
:::

::: proof
Let $P = \prod_{q \in Q} q$, with the projections $\pi_q$. Choose a set of monomorphisms $m_i \colon A_i \to P$, $i \in I$, with one member of each subobject of $P$. Let $M$, with the legs $n_i \colon M \to A_i$ and $m \colon M \to P$, be the limit of the diagram of all the $m_i$. So $m = m_i \circ n_i$ for each $i$. Then $m$ is a monomorphism: if $m \circ a = m \circ b$, then $m_i \circ n_i \circ a = m_i \circ n_i \circ b$, so $n_i \circ a = n_i \circ b$ for all $i$, and $a = b$ by the uniqueness in the limit. So $[m]$ is the least element of $\operatorname{Sub}(P)$.

For uniqueness, let $f, g \colon M \to Y$, and let $e \colon E \to M$ be their equalizer. Then $m \circ e$ is a monomorphism, so $m \circ e = m_i \circ v$ for some $i$ and an isomorphism $v$. Then
$$ m \circ e \circ v^{-1} \circ n_i = m_i \circ n_i = m , $$
so $e \circ v^{-1} \circ n_i = 1_M$, since $m$ is a monomorphism. So $f = f \circ e \circ v^{-1} \circ n_i = g \circ e \circ v^{-1} \circ n_i = g$.

For existence, let $Y$ be an object. Let $J$ be the set of the pairs $(q, h)$ with $q \in Q$ and $h \colon Y \to q$. Let $j \colon Y \to \prod_{(q, h) \in J} q$ have the components $h$, and let $k \colon P \to \prod_{(q, h) \in J} q$ have the components $\pi_q$. If $j \circ a = j \circ b$, then $h \circ a = h \circ b$ for all $(q, h) \in J$, so $a = b$, since $Q$ is coseparating. So $j$ is a monomorphism. Let $(V, v_1, v_2)$ be a pullback of $k$ and $j$, with $v_1 \colon V \to P$ and $v_2 \colon V \to Y$. By @prop:lim-mono-pullback, $v_1$ is a monomorphism, so $[m] \le [v_1]$, and $m = v_1 \circ w$ for some $w$. Then $v_2 \circ w$ is a morphism from $M$ to $Y$, so $Y$ receives a morphism from $M$.
:::

::: lean lem:aft-special-initial
:::

::: theorem thm:aft-special (Special adjoint functor theorem)
Let $\mathcal{D}$ be a complete, well-powered category with a coseparating set, and let $G \colon \mathcal{D} \to \mathcal{C}$ be a functor. Then $G$ has a left adjoint exactly when $G$ preserves limits.
:::

::: proof
A right adjoint preserves limits (@thm:adj-preserves-limits). Conversely, let $G$ preserve limits. For each object $X$ of $\mathcal{C}$, the category $(X \downarrow G)$ satisfies the conditions of @lem:aft-special-initial, by @lem:aft-comma-special. So it has an initial object, and $G$ has a left adjoint by @lem:aft-comma-initial.
:::

::: lean thm:aft-special
:::

This theorem is the **special adjoint functor theorem**. Its proof builds $F(X)$ as the least subobject of $(P, p)$, where $P = \prod_{(q, f) \in Q'} q$ and $p \colon X \to G(P)$ has the components $f$. Three instances show what this gives.

1. Let $I \colon \mathsf{CHaus} \to \mathsf{Top}$ be the inclusion. The category $\mathsf{CHaus}$ is complete (@prop:aft-compact-complete), well-powered and has the coseparator $[0, 1]$. Here $Q'$ is the set $J$ of the continuous maps $X \to [0, 1]$, so $P = [0, 1]^J$ and $p = e$ is the map of @prop:adj-stone-cech. A subobject of $(P, e)$ is a closed subset of $P$ that contains $e(X)$. The least one is the closure of $e(X)$, which is the $\beta X$ of Chapter 6.
2. Let $U \colon \mathsf{Vect}_K \to \mathsf{Set}$ be the forgetful functor. The category $\mathsf{Vect}_K$ is complete, $U$ preserves limits, the subobjects are the subspaces, and $K$ is a coseparator. For a set $S$, $Q'$ is the set $K^S$ of the maps $S \to K$, so $P = K^{K^S}$ and $p(s) = (u(s))_{u \in K^S}$. The least subobject of $(P, p)$ is the span of $p(S)$, the free vector space on $S$.
3. In $\mathsf{Set}$, which is complete, well-powered and has the coseparator $\{0, 1\}$, each functor $\mathsf{Set} \to \mathcal{C}$ that preserves limits has a left adjoint. For instance, $Z \mapsto Z^Y$ preserves limits, and its left adjoint is $- \times Y$ (@prop:adj-exponential).

::: check chk:aft-special
1. How many subobjects does a cyclic group of order $6$ have in $\mathsf{Grp}$?
2. Is $\mathbb{Z}$ a coseparator in $\mathsf{Ab}$? Test it on the identity and the zero map of $\mathbb{Z}/2$.
3. In the proof of @lem:aft-special-initial, why is the diagram of all the $m_i$ small?
:::
