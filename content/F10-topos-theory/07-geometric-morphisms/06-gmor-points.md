---
title: Points
---

Section 7.1 found the stalk of a sheaf as the inverse image of a point. This section takes the converse as the definition and computes the points of presheaf toposes and of spaces.

::: definition def:gmor-point (Point of a topos) {lean="none: this chapter has no Lean ties"}
A **point of a topos** $\mathcal{E}$ is a geometric morphism $p \colon \mathsf{Set} \to \mathcal{E}$. The points and their transformations form the category $\mathsf{Pt}(\mathcal{E}) = \mathsf{Geom}(\mathsf{Set}, \mathcal{E})$. For an object $X$, the set $X_p = p^\ast X$ is the *stalk* of $X$ at $p$.
:::

For a Grothendieck topos $\mathsf{Sh}(\mathcal{C}, J)$, @thm:gmor-continuous makes $\mathsf{Pt}$ equivalent to $\mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$. Its objects form a class, not a set, but each flat functor is determined by sets $A(c)$ and maps $A(f)$.

## Points of presheaf toposes

::: proposition prop:gmor-points-presheaf (Points of a presheaf topos) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{C}$ be small.

1. $\mathsf{Pt}(\mathsf{PSh}(\mathcal{C}))$ is equivalent to the category of the functors $A \colon \mathcal{C} \to \mathsf{Set}$ with $\operatorname{el}(A)$ cofiltered and the natural transformations between them.
2. The point $\operatorname{ev}_c$ with the inverse image $P \mapsto P(c)$ corresponds to $\mathcal{C}(c, -)$. The transformations $\operatorname{ev}_c \Rightarrow \operatorname{ev}_{c'}$ correspond to the arrows $g \colon c' \to c$, by $P(c) \to P(c')$, $x \mapsto x \cdot g$. So $c \mapsto \operatorname{ev}_c$ is a full and faithful functor $\mathcal{C}^{\mathrm{op}} \to \mathsf{Pt}(\mathsf{PSh}(\mathcal{C}))$.
:::

::: proof
Part 1 is @thm:gmor-diaconescu with @thm:gmor-filtering. For part 2, Section 7.3 found $P \otimes \mathcal{C}(c, -) \cong P(c)$. The natural transformations $\mathcal{C}(c, -) \Rightarrow \mathcal{C}(c', -)$ correspond to the elements of $\mathcal{C}(c', c)$, by the Yoneda lemma, and $g$ acts on $P$ by restriction.
:::

::: example ex:gmor-points-examples (Points of four presheaf toposes)
1. *Graphs.* Let $A \colon \mathbb{G} \to \mathsf{Set}$ be flat. The only arrow into $V$ is $1_V$, so (F2) for two elements of $A(V)$ makes them equal: $A(V)$ has at most one element. For $a \in A(V)$, (F3) for the pair $s, t$ fails if $A(s) a = A(t) a$, since $s h \neq t h$ for the only $h$ into $V$. If $A(V) = \varnothing$, (F1) and (F2) make $A(E)$ one point, and $A \cong \mathbb{G}(E, -)$. If $A(V) = \{v\}$, (F2) makes each edge equal to $A(s) v$ or $A(t) v$, and these differ, so $A \cong \mathbb{G}(V, -)$. So $\mathsf{Pt}(\mathsf{PSh}(\mathbb{G})) \simeq \mathbb{G}^{\mathrm{op}}$: the vertex point, the edge point, and the source and target transformations of Section 7.1. The test `TestGraphPoints` checks this for values with at most three elements.
2. *Posets.* Let $P$ be a poset, with an arrow $d \to c$ when $d \leq c$. Parallel arrows are equal, so (F3) always holds, and (F2) for $a, a' \in A(c)$ gives $a = a'$. So a flat $A$ is the set $F$ of the $c$ with $A(c) \neq \varnothing$. This set is a *filter*: it is not empty, it is closed upward, and each two members have a lower bound in $F$. There is a transformation $F \Rightarrow F'$, and then exactly one, when $F \subseteq F'$. The point $\operatorname{ev}_c$ is the filter ${\uparrow} c$.
3. *The chain $\cdots < 2 < 1 < 0$.* Take $\mathbb{N}$ with an arrow $m \to n$ when $m \geq n$, as in the exercises of Chapter 6. A presheaf is a sequence $P(0) \to P(1) \to P(2) \to \cdots$. The filters of item 2 are the sets $\{0, \ldots, n\}$, which give $\operatorname{ev}_n$, and all of $\mathbb{N}$. The last one gives a point $p_\infty$ that is not a stage. By @eq:gmor-tensor-elements its stalk is $\operatorname{colim}_n P(n)$. There is a transformation $\operatorname{ev}_n \Rightarrow \operatorname{ev}_m$ exactly when $n \leq m$, and one $\operatorname{ev}_n \Rightarrow p_\infty$ for each $n$, the map into the colimit. None leaves $p_\infty$. So in $\mathsf{Pt}$ the points form the chain $\operatorname{ev}_0 \to \operatorname{ev}_1 \to \operatorname{ev}_2 \to \cdots \to p_\infty$, with $p_\infty$ at the end. In the order $\cdots < 2 < 1 < 0$ of the stages, $p_\infty$ is the filter of a stage below all stages, at the open left end. No stage is there, so $p_\infty$ is new. @fig:gmor-chain-point draws it.
4. *Groups.* Let $G$ be a group, so that $\mathsf{PSh}(G)$ is the topos of right $G$-sets. A functor $A \colon G \to \mathsf{Set}$ is a set $T$ with a left action. (F1) says $T \neq \varnothing$, (F2) says that the action is transitive, and (F3) says that $g t = g' t$ implies $g = g'$. So $T$ is a free transitive left $G$-set, isomorphic to $G$. There is one point up to isomorphism, $\operatorname{ev}$, and its inverse image forgets the action. By part 2 of the proposition, its endomorphisms are the maps $\tau^g(x) = x \cdot g$, with $\tau^g \tau^h = \tau^{h g}$. So the transformations of the point form the group $G^{\mathrm{op}}$, which is isomorphic to $G$ by $g \mapsto g^{-1}$. For left $G$-sets the maps $x \mapsto g \cdot x$ compose as $G$.
:::

::: figure fig:gmor-chain-point {fig=f10-gmor-chain-point width=0.9}
The chain $\cdots \to 3 \to 2 \to 1 \to 0$ and its points. Each stage $n$ gives the filter $\{0, \ldots, n\}$, drawn as a bar. The whole chain is one more filter, the point $p_\infty$. Below, the presheaf $P(n) = \{0, \ldots, n\}$ with the inclusions: its stalks at the stages are finite, and its stalk at $p_\infty$ is $\mathbb{N}$. The program checks on a chain of length $12$ that each filter is an initial segment and that the stalks grow by one point at each step.
:::

## Points of spaces

A closed set $C$ of a space $X$ is *irreducible* if it is not empty and two open sets that meet $C$ have an intersection that meets $C$.

::: definition def:gmor-sober (Sober space) {lean="none: this chapter has no Lean ties"}
A space $X$ is a **sober space** if each irreducible closed set is the closure of exactly one point.
:::

::: theorem thm:gmor-points-space (Points of a space) {lean="none: this chapter has no Lean ties"}
Let $X$ be a space.

1. A point $p$ of $\mathsf{Sh}(X)$ gives a map of frames $\varphi_p \colon \mathsf{Open}(X) \to \{0, 1\}$ with $p^\ast \mathsf{y}(U) \cong \mathsf{y}(\varphi_p(U))$. This gives an equivalence of $\mathsf{Pt}(\mathsf{Sh}(X))$ with the ordered set of these frame maps. So $p$ is fixed by $\varphi_p$ up to a unique isomorphism, and each point has only the identity as automorphism.
2. The maps of frames $\mathsf{Open}(X) \to \{0, 1\}$ correspond to the irreducible closed sets $C$, by $\varphi(U) = 1$ exactly when $U$ meets $C$.
3. The stalk at $x \in X$ is the point with $C = \overline{\{x\}}$. The map from $X$ to the isomorphism classes of points is a bijection if and only if $X$ is sober.
4. There is a transformation $p \Rightarrow q$ exactly when $C_p \subseteq C_q$. For the stalks at $x$ and $y$, this means $x \in \overline{\{y\}}$, and the transformation is the map of stalks $F_x \to F_y$.
:::

::: proof
*Part 1.* $\{0, 1\}$ is the frame of the one-point space, so $\mathsf{Set} \simeq \mathsf{Sh}(\{0, 1\})$. Composition with this equivalence gives $\mathsf{Pt}(\mathsf{Sh}(X)) \simeq \mathsf{Geom}(\mathsf{Sh}(\{0, 1\}), \mathsf{Sh}(\mathsf{Open}(X)))$. Now apply @prop:gmor-frames.

*Part 2.* Let $\varphi$ be a frame map and $W$ the union of the open sets $U$ with $\varphi(U) = 0$. Then $\varphi(W) = 0$, as $\varphi$ preserves joins. So $\varphi(U) = 0$ exactly when $U \subseteq W$, that is, when $U$ misses $C = X \setminus W$. $C$ is not empty, since $\varphi(X) = 1$. If $U$ and $V$ meet $C$, then $\varphi(U \cap V) = \varphi(U) \wedge \varphi(V) = 1$, so $U \cap V$ meets $C$. Conversely, for an irreducible closed $C$ the rule $\varphi_C(U) = 1$ when $U$ meets $C$ preserves joins, the top since $C \neq \varnothing$, and binary meets by irreducibility. The union of the open sets that miss $C$ is $X \setminus C$, so $C$ is recovered from $\varphi_C$. The empty closed set is excluded: it would send $X$ to $0$.

*Part 3.* The stalk functor of Section 7.1 sends $\mathsf{y}(U)$ to the stalk $\mathsf{y}(U)_x$, which is $1$ when $x \in U$ and empty otherwise. An open set meets $\overline{\{x\}}$ exactly when it contains $x$. So the stalk point has $C = \overline{\{x\}}$, and by parts 1 and 2 the map $x \mapsto [\text{stalk at } x]$ is the map $x \mapsto \overline{\{x\}}$ to the irreducible closed sets. It is a bijection exactly when $X$ is sober.

*Part 4.* By part 1 a transformation exists exactly when $\varphi_p \leq \varphi_q$, that is, when each open set that meets $C_p$ meets $C_q$. This holds when $C_p \subseteq C_q$. Conversely, if $z \in C_p \setminus C_q$, the open set $X \setminus C_q$ contains $z$, so it meets $C_p$ and misses $C_q$. For stalks, $\overline{\{x\}} \subseteq \overline{\{y\}}$ means $x \in \overline{\{y\}}$. Then each open set around $x$ contains $y$, and the germs at $x$ map to germs at $y$.
:::

::: example ex:gmor-sober-examples (Sober and not sober)
1. *The Sierpiński space* $S = \{0, 1\}$, with the open sets $\varnothing$, $\{1\}$ and $S$. Its closed sets are $S$, $\{0\}$ and $\varnothing$. Both nonempty ones are irreducible, $S = \overline{\{1\}}$ and $\{0\} = \overline{\{0\}}$, so $S$ is sober. The smallest open set around $0$ is $S$, so $F_0 = F(S)$, and $F_1 = F(\{1\})$. As $0 \in \overline{\{1\}}$, there is a transformation from the stalk at $0$ to the stalk at $1$, the restriction $F(S) \to F(\{1\})$. There is none back. This matches the description of $\mathsf{Sh}(S)$ as the maps of sets in @ex:gira-localic.
2. *Hausdorff spaces.* In a Hausdorff space an irreducible closed set has one point, since two points have disjoint neighborhoods. So $\mathbb{R}$ and $\mathbb{Q}$ are sober, and the points of $\mathsf{Sh}(\mathbb{R})$ are the real numbers. In $\mathbb{Q}$, let $\varphi(U) = 1$ when $U$ contains all rationals of some interval around $\sqrt{2}$. This rule gives no point. The sets $U_n = \{ q : |q - \sqrt{2}| > 1/n \}$ cover $\mathbb{Q}$, so $\varphi$ is $1$ on their join, but $\varphi(U_n) = 0$ for each $n$.
3. *The cofinite topology.* Let $Z$ be an infinite set whose closed sets are $Z$ and the finite sets. Each point is closed. A finite set with at least two points is the union of two smaller closed sets, so it is not irreducible. The set $Z$ is irreducible, since two nonempty open sets are cofinite and meet. But $Z$ is the closure of no point. So $Z$ is not sober, and $\mathsf{Sh}(Z)$ has one point more, the *generic point* $\omega$, with $\varphi_\omega(U) = 1$ for each nonempty $U$. Its stalk is the colimit of $F(U)$ over the nonempty open sets. Each $x$ has a transformation $x \Rightarrow \omega$.
:::

@fig:gmor-sober draws the first and the third example.

::: figure fig:gmor-sober {fig=f10-gmor-sober width=0.9}
Left: the Sierpiński space, its two irreducible closed sets, and the transformation from the stalk at $0$ to the stalk at $1$. Right: a finite piece of the cofinite topology on an infinite set, with the closed points and the whole set as one more irreducible closed set, the generic point. The program lists the closed sets of the Sierpiński space and of the cofinite topology on six points, and it tests which are irreducible. On six points only the singletons are irreducible. The whole infinite set is added by hand.
:::

For the empty space, $\mathsf{Open}(\varnothing)$ has one element, so $0 = 1$ in it, and no frame map reaches $\{0, 1\}$. The topos $\mathsf{Sh}(\varnothing)$ is equivalent to $1$ and has no point.

::: check chk:gmor-points
Let $X = \{a, b\}$ with the open sets $\varnothing$, $\{a\}$ and $X$, and let $F$ be the sheaf with $F(X) = \{1, 2\}$, $F(\{a\}) = \{1\}$. List the points of $\mathsf{Sh}(X)$, the stalks of $F$, and the transformations between the points.
:::
