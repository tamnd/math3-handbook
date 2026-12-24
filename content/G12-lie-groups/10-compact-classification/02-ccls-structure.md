---
title: The structure of compact connected groups
---

The group $U(2)$ is not a product of a torus and $SU(2)$, but almost. Each unitary matrix is $zk$ with a scalar $z$ and $k \in SU(2)$, and only the pairs $(z, k)$ and $(-z, -k)$ give the same matrix. So $U(2) = (U(1) \times SU(2))/\{\pm(1, I)\}$. This section proves that each compact connected group has such a form. The central step is Weyl's theorem: if the Lie algebra of a compact connected group has the center $0$, then the universal covering group is compact.

## Two lemmas

::: lemma lem:ccls-pi1-generated (Finitely generated fundamental groups) {lean="none: Mathlib has the fundamental group of a space, but not this result for compact manifolds"}
Let $M$ be a compact connected manifold. Then the group $\pi_1(M)$ is finitely generated.
:::

::: proof
Let $p \colon \widetilde M \to M$ be the universal covering, and let $\Gamma \cong \pi_1(M)$ be its group of deck transformations. It permutes the points of each fiber transitively (@thm:covr-deck-group). Each point of $\widetilde M$ has an open neighborhood with compact closure. The images of these neighborhoods are open and cover $M$, so finitely many of them do. Let $U$ be the union of the finitely many neighborhoods. Then $\overline U$ is compact, $p(U) = M$, and the sets $\gamma U$ with $\gamma \in \Gamma$ cover $\widetilde M$. Let $S = \{\gamma \in \Gamma : \gamma U \cap U \ne \varnothing\}$.

*$S$ is finite.* Suppose that there are infinitely many different $\gamma_n \in S$. Choose $x_n \in U$ with $\gamma_nx_n \in U$. After we pass to a subsequence, $x_n \to x$ and $\gamma_nx_n \to y$ in $\overline U$. As $p(\gamma_nx_n) = p(x_n)$, we get $p(x) = p(y)$, so $y = \delta x$ with a $\delta \in \Gamma$. Let $V$ be an open neighborhood of $x$ on which $p$ is injective. For large $n$ the points $x_n$ and $\delta^{-1}\gamma_nx_n$ are both in $V$, and $p$ has the same value at them. So $\delta^{-1}\gamma_nx_n = x_n$. A deck transformation with a fixed point is the identity, so $\gamma_n = \delta$ for all large $n$. This is a contradiction.

*$S$ generates $\Gamma$.* Let $\Gamma'$ be the subgroup that $S$ generates. The open sets $\bigcup_{\gamma \in \Gamma'}\gamma U$ and $\bigcup_{\gamma \notin \Gamma'}\gamma U$ cover $\widetilde M$. If they had a common point, then $\gamma'u = \gamma u'$ with $\gamma' \in \Gamma'$, $\gamma \notin \Gamma'$ and $u, u' \in U$. Then $\gamma'^{-1}\gamma \in S$, so $\gamma \in \Gamma'$, a contradiction. So the two sets are disjoint. As $\widetilde M$ is connected and the first set is not empty, the second one is empty. So $\Gamma' = \Gamma$.
:::

For the second lemma let $T$ be a maximal torus of a compact connected group $G$. Let $\mathbb{Z}\Phi \subseteq X^*(T)$ be the lattice that the roots generate, and
$$ P = \{ \lambda \in i\mathfrak{t}^* : \lambda(\alpha^\vee) \in \mathbb{Z} \text{ for all } \alpha \in \Phi \} . $$ {#eq:ccls-weight-lattice}
If $\mathfrak{g}$ has the center $0$, then $\Phi$ is the root system of $\mathfrak{g}_{\mathbb{C}}$ (@prop:mtor-roots-a9), and $P$ is its weight lattice (@def:hwm-weight-lattice).

::: lemma lem:ccls-center-bound (The center and the lattices) {lean="none: the statement uses the roots of a compact Lie group, which this library has not defined yet"}
Let $G$ be a compact connected Lie group with a maximal torus $T$.

1. $Z(G)$ is isomorphic to the group $\operatorname{Hom}(X^*(T)/\mathbb{Z}\Phi, U(1))$.
2. $\mathbb{Z}\Phi \subseteq X^*(T) \subseteq P$. If $\mathfrak{g}$ has the center $0$, then $\mathbb{Z}\Phi$ has a finite index in $P$, and $|Z(G)|$ is the index of $\mathbb{Z}\Phi$ in $X^*(T)$. So $|Z(G)| \le [P : \mathbb{Z}\Phi]$.
:::

::: proof
*Part 1.* An element $t \in T$ gives the homomorphism $\lambda \mapsto e^\lambda(t)$ from $X^*(T)$ to $U(1)$. For $T = U(1)^r$ we have $X^*(T) \cong \mathbb{Z}^r$, and $t = (t_1, \dots, t_r)$ goes to the homomorphism with the values $t_1, \dots, t_r$ on the basis. So we get an isomorphism from $T$ to $\operatorname{Hom}(X^*(T), U(1))$. By @eq:mtor-center-roots $t$ is central exactly if $e^\alpha(t) = 1$ for all $\alpha \in \Phi$. This means that the homomorphism of $t$ is $1$ on $\mathbb{Z}\Phi$. Such homomorphisms are the homomorphisms of the quotient $X^*(T)/\mathbb{Z}\Phi$.

*Part 2.* Roots are elements of $X^*(T)$ by definition. By @thm:mtor-su2-root each $\alpha^\vee$ is in $X_*(T)$, and the elements of $X^*(T)$ have integer values on $X_*(T)$. So $X^*(T) \subseteq P$. If $\mathfrak{g}$ has the center $0$, then the index is finite by @prop:hwm-index. A finite abelian group $A$ is a sum of cyclic groups, so $\operatorname{Hom}(A, U(1))$ has $|A|$ elements.
:::

## Weyl's theorem on finite coverings

::: theorem thm:ccls-weyl-finite (Weyl's theorem on the universal covering) {lean="none: the proof needs the universal covering group, which Mathlib does not have"}
Let $G$ be a compact connected Lie group whose Lie algebra has the center $0$. Then $\pi_1(G)$ and $Z(G)$ are finite, and the universal covering group $\widetilde G$ is compact.
:::

::: proof
The bound in @lem:ccls-center-bound holds for each compact connected group with the algebra $\mathfrak{g}$. If $\pi_1(G)$ were infinite, there would be such groups with centers of any size.

Let $\Gamma \subseteq \widetilde G$ be the kernel of the covering $\widetilde G \to G$. It is a discrete central subgroup and isomorphic to $\pi_1(G)$ (@thm:lcor-universal-cover-group). By @lem:ccls-pi1-generated the abelian group $\Gamma$ is finitely generated. So it is a finite sum of cyclic groups (@thm:snf-structure). Suppose that $\Gamma$ is infinite. Then one of the cyclic groups is $\mathbb{Z}$, so for each $m \ge 1$ there is a subgroup $\Gamma_m \subseteq \Gamma$ of index $m$. The group $G_m = \widetilde G/\Gamma_m$ is a connected Lie group with the Lie algebra $\mathfrak{g}$, and $G_m \to G$ is a covering with $m$ sheets. A space with a covering map with finitely many sheets to a compact space is compact. So $G_m$ is compact, and its center contains $\Gamma/\Gamma_m$ with $m$ elements.

Fix a maximal abelian subalgebra $\mathfrak{t}$ of $\mathfrak{g}$. By @prop:mtor-maximal it is the Lie algebra of a maximal torus in each $G_m$. The roots, the coroots and $P$ depend only on $\mathfrak{t} \subseteq \mathfrak{g}$, so the number $[P : \mathbb{Z}\Phi]$ is the same for all $m$. By @lem:ccls-center-bound we get $m \le [P : \mathbb{Z}\Phi]$ for all $m$. This is a contradiction. So $\Gamma$ is finite, and $\widetilde G$ is compact because it covers $G$ with $|\Gamma|$ sheets. The center of $G$ is finite by @lem:ccls-center-bound.
:::

For $U(1)$ the theorem fails: its universal covering group is $\mathbb{R}$. So the center must be $0$.

## The structure theorem

::: theorem thm:ccls-structure (Structure of compact connected groups) {lean="none: the proof needs the universal covering group, which Mathlib does not have"}
Let $G$ be a compact connected Lie group, with $\mathfrak{g} = \mathfrak{z} \oplus \mathfrak{s}$ as in @eq:mtor-split. Let $A$ be the identity component of $Z(G)$, and $\widetilde S$ the simply connected Lie group with the Lie algebra $\mathfrak{s}$.

1. $A$ is a torus with the Lie algebra $\mathfrak{z}$, and $\widetilde S$ is compact.
2. Let $p \colon \widetilde S \to G$ be the homomorphism with the derivative $\mathfrak{s} \subseteq \mathfrak{g}$. The map $m \colon A \times \widetilde S \to G$, $m(a, k) = a\,p(k)$, is an onto homomorphism and a covering map. Its kernel $\Gamma$ is finite and central. So
$$ G \cong (A \times \widetilde S)/\Gamma . $$ {#eq:ccls-structure}
3. $p(\widetilde S)$ is the commutator subgroup $[G, G]$. So $[G, G]$ is a closed connected subgroup with the Lie algebra $\mathfrak{s}$, and $G = A \cdot [G, G]$.
:::

::: proof
*Part 1.* $Z(G)$ is closed in $G$ and has the Lie algebra $\mathfrak{z}$ (@cor:gliea-center). So $A$ is a compact connected abelian Lie group, which is a torus. The Killing form of $\mathfrak{s}$ is negative definite. By @thm:lhaa-compact-algebra there is a compact Lie group with the algebra $\mathfrak{s}$, and we take its identity component. Its Lie algebra has the center $0$. So its universal covering group $\widetilde S$ is compact by @thm:ccls-weyl-finite.

*Part 2.* The homomorphism $p$ exists by @thm:lcor-integrate. Since $A$ is central, $m$ is a homomorphism. Its derivative is the map $(Z, X) \mapsto Z + X$ from $\mathfrak{z} \oplus \mathfrak{s}$ to $\mathfrak{g}$, which is bijective. By @lem:lcor-covering-hom $m$ is onto and a covering map with a discrete central kernel. A discrete closed subgroup of the compact group $A \times \widetilde S$ is finite.

*Part 3.* Let $K = p(\widetilde S)$. It is compact, so closed, and its Lie algebra is $\mathfrak{s}$. By part 2 we have $G = AK$ with $A$ central, so $[G, G] = [K, K] \subseteq K$. For the other inclusion we show that $K$ is generated by commutators. The images $\varphi_\alpha(SU(2))$ with $\alpha \in \Phi$ (@thm:mtor-su2-root) lie in $K$. Their Lie algebras span $\mathfrak{s}$, because the elements $i\alpha^\vee$ span $\mathfrak{t}_{\mathfrak{s}}$ over $\mathbb{R}$, and the root spaces give the rest. Let $X_1, \dots, X_d$ be a basis of $\mathfrak{s}$ from these algebras. The map $(t_1, \dots, t_d) \mapsto \exp(t_1X_1) \cdots \exp(t_dX_d)$ has a bijective derivative at $0$, so its image contains a neighborhood of $e$ in $K$. As $K$ is connected, the subgroups $\varphi_\alpha(SU(2))$ generate $K$. An element of $SU(2)$ is conjugate to some $d(2t)$. With the matrix $J$ of @eq:mtor-j we have $Jd(t)^{-1}J^{-1} = d(t)$, so $d(2t) = d(t)Jd(t)^{-1}J^{-1}$ is a commutator. So $K \subseteq [G, G]$.
:::

::: corollary cor:ccls-semisimple (Compact semisimple groups) {lean="none: the proof needs the theorem of Weyl on the universal covering, which this library has not stated yet"}
For a compact connected Lie group $G$ the following are equivalent: $\mathfrak{g}$ has the center $0$; $Z(G)$ is finite; $\pi_1(G)$ is finite; $G = [G, G]$. Such a group is called semisimple.
:::

::: proof
If $\mathfrak{z} = 0$, then the center and $\pi_1(G)$ are finite by @thm:ccls-weyl-finite, and $G = [G, G]$ by @thm:ccls-structure. Now let $\mathfrak{z} \ne 0$. Then $Z(G)$ contains the torus $A \ne \{e\}$. The group $[G, G]$ has a smaller dimension than $G$. And $\mathfrak{z} \times \widetilde S$ is a simply connected group that covers $G$ and is not compact. So the covering has infinitely many sheets, and $\pi_1(G)$ is infinite.
:::

With this convention the trivial group is semisimple.

::: example ex:ccls-unitary-structure (The unitary groups)
For $G = U(n)$ we have $\mathfrak{z} = i\mathbb{R}I$ and $\mathfrak{s} = \mathfrak{su}(n)$. So $A$ is the group of the scalars, and $\widetilde S = SU(n)$. The kernel of $m(z, k) = zk$ consists of the pairs $(\zeta^{-1}, \zeta I)$ with $\zeta^n = 1$. So $U(n) \cong (U(1) \times SU(n))/(\mathbb{Z}/n)$. For $n = 2$ we see the covering in the lattices of @fig:ccls-structure. In $i\mathfrak{t}$ we write $(x, y)$ for $\operatorname{diag}(x, y)$. The cocharacters of $U(2)$ are the points of $\mathbb{Z}^2$. The cocharacters of $U(1) \times SU(2)$ are the integer combinations of $(1, 1)$ and $(1, -1)$. They form a sublattice of index $2$, and $2$ is the order of the kernel.
:::

::: figure fig:ccls-structure {fig=g12-ccls-structure width=1.0}
Cocharacters in the plane $i\mathfrak{t}$ of $U(2)$. Left: the universal covering group $\mathbb{R} \times SU(2)$ has only the multiples of the coroot $(1, -1)$, which are the filled points. Middle: $U(1) \times SU(2)$. Right: $U(2)$, with all points of $\mathbb{Z}^2$. The more points, the smaller the group.
:::

::: check chk:ccls-structure
1. Write $SO(4)$ in the form of @eq:ccls-structure. What are $A$, $\widetilde S$ and $\Gamma$?
2. Why does @lem:ccls-pi1-generated need that $M$ is compact? Give a connected surface whose fundamental group is not finitely generated.
3. What is $[G, G]$ for $G = U(n)$?
:::
