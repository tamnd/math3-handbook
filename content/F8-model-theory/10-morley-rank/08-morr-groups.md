---
title: Groups with a rank
---

A subgroup $H$ of $K$ divides $K$ into cosets, and all cosets look like $H$. This section draws three consequences for groups with a rank: chains stop, there is a smallest definable subgroup of finite index, and it has degree $1$.

A group *definable* in $\mathfrak{M}$ is a definable set $G \subseteq M^n$ with a definable multiplication. Then the inverse is definable as well. Examples are the additive and the multiplicative group of a field, and the groups of matrices over it. By @thm:morr-totally-transcendental all definable sets in a model of an ω-stable theory have ranks. We take the ranks and degrees in an $\aleph_0$-saturated elementary extension.

## Chains

::: theorem thm:morr-chains (Chains of definable subgroups)
Let $G$ be a group that is definable in a model of an ω-stable theory.

1. Let $H \subsetneq K$ be definable subgroups of $G$. If the index of $H$ in $K$ is infinite, then $\operatorname{MR}(H) < \operatorname{MR}(K)$. If the index is a finite number $m$, then $\operatorname{MR}(H) = \operatorname{MR}(K)$ and $\operatorname{MD}(K) = m \operatorname{MD}(H)$.
2. There is no infinite chain $H_0 \supsetneq H_1 \supsetneq H_2 \supsetneq \cdots$ of definable subgroups.
3. The intersection of any family of definable subgroups is the intersection of finitely many of them, so it is definable.
4. Each injective definable homomorphism $f \colon G \to G$ is onto.
:::

::: proof
*Part 1.* The map $x \mapsto gx$ is a definable bijection from $H$ to $gH$. So all cosets have the rank $\alpha$ and the degree of $H$. If there are infinitely many cosets, then $\operatorname{MR}(K) \geq \alpha + 1$. If there are $m$ of them, then $K$ is a disjoint union of $m$ sets of rank $\alpha$ and degree $\operatorname{MD}(H)$, and the rules of Section 10.3 apply.

*Part 2.* By part 1 each step lowers the rank, or keeps the rank and lowers the degree. The rank can go down finitely often, since there is no infinite descending sequence of ordinals. After the last time, the degree goes down finitely often.

*Part 3.* If no finite subfamily has the same intersection as the family, then we can choose $H_1, H_2, \dots$ in the family such that $H_1 \cap \dots \cap H_{k+1}$ is a proper subgroup of $H_1 \cap \dots \cap H_k$ for each $k$. This contradicts part 2.

*Part 4.* The subgroup $f(G)$ has the rank and the degree of $G$, since $f$ is a definable bijection onto it. By part 1 it is not a proper subgroup.
:::

@fig:morr-groups shows a chain that stops. By part 4 the group $(\mathbb{Z}, +)$ is not ω-stable, since $x \mapsto 2x$ is injective and not onto.

::: figure fig:morr-groups {fig=f8-morr-groups width=0.8}
The chain $\mathbb{C}^* \times \mathbb{C}^* \supsetneq \mathbb{C}^* \times \mu_6 \supsetneq \mathbb{C}^* \times \mu_3 \supsetneq \mathbb{C}^* \times 1 \supsetneq 1 \times 1$ with its pairs of rank and degree. Each step lowers the rank, or it keeps the rank and lowers the degree. The areas have no meaning.
:::

## The connected component

::: definition def:morr-connected (Connected component)
Let $G$ be a group that is definable in a model of an ω-stable theory. The **connected component of a definable group** $G$ is the intersection $G^\circ$ of all definable subgroups of finite index in $G$. The group $G$ is *connected* if $G = G^\circ$.
:::

By part 3 of @thm:morr-chains, $G^\circ$ is an intersection of finitely many subgroups of finite index. So it is definable and has finite index, and it is the smallest definable subgroup of finite index. A definable automorphism of $G$ permutes the definable subgroups of finite index, so it maps $G^\circ$ to itself. In particular $G^\circ$ is a normal subgroup. The formula of $G^\circ$ defines the connected component in each elementary extension $\mathfrak{N}$, too. If a formula $\psi(x, b)$ with $b$ in $N$ defined a subgroup of index $m$ that does not contain it, then some $b'$ in $M$ would do the same in $\mathfrak{M}$.

::: corollary cor:morr-finite-kernel (Finite kernels)
Let $G$ be connected, and let $f \colon G \to G$ be a definable homomorphism with a finite kernel. Then $f$ is onto.
:::

::: proof
The fibers of $f$ are cosets of the kernel. So $\operatorname{MR}(f(G)) = \operatorname{MR}(G)$ by @prop:morr-rank-rules. By part 1 of @thm:morr-chains the index of $f(G)$ in $G$ is finite, so $f(G) = G$.
:::

::: example ex:morr-components (Two groups)

1. *$\mathbb{C}^* \times \mathbb{Z}/3$.* In the field $\mathbb{C}$ let $G = \mathbb{C}^* \times \mu_3$, where $\mu_3$ is the group of the cube roots of unity. A definable subgroup of finite index in $\mathbb{C}^*$ is infinite, so it is cofinite, and two of its cosets would meet. So $\mathbb{C}^*$ is connected. The subgroup $H = \mathbb{C}^* \times \{1\}$ has index $3$. A definable subgroup of finite index in $G$ meets $H$ in a subgroup of finite index of $H$, so it contains $H$. So $G^\circ = H$. The rank of $G$ is $1$ and its degree is $3$, the number of the cosets.
2. *$G = (\mathbb{Z}/4)^{(\omega)}$,* the group of the sequences in $\mathbb{Z}/4$ with finitely many nonzero entries, in the language of groups. Let $G_2$ be the subgroup of the elements $x$ with $2x = 0$. Then $G_2 = 2G$, and $x \mapsto 2x$ gives $G/G_2 \cong G_2$.

   Let $\mathfrak{N}$ be an elementary extension. It satisfies $4x = 0$, and $2x = 0$ only for $x \in 2N$. Lift an $\mathbb{F}_2$-basis of $N / 2N$ to $N$. The lift is a basis of $N$ as a module over $\mathbb{Z}/4$, so each element outside $2N$ belongs to a basis. Let $A \subseteq N$ be finite. Then $N = W \oplus W'$, where $A \subseteq W$, $W$ is finite and both parts are free. Let $c = w + u$ and $c' = w' + u'$ with $w, w' \in W$ and $u, u' \in W'$.

   *Outside finitely many cosets.* Let $u, u' \notin 2W'$. Take bases of $W'$ that contain $u$ and $u'$. Some automorphism is the identity on $W$, maps $u$ to $u' + w' - w$ and maps the other elements of the first basis to those of the second. It maps $c$ to $c'$. So all elements outside the finite union $W + G_2$ of cosets have one type over $A$.

   *Inside $G_2$.* Let $c, c' \in G_2 \setminus W$. Then $u = 2v$ and $u' = 2v'$ are not $0$, and $w' - w \in W \cap G_2 = 2W$, say $w' - w = 2t$. As before, some automorphism is the identity on $W$ and maps $v$ to $v' + t$. It maps $c$ to $c'$. So a definable subset of $G_2$ is finite or cofinite in $G_2$, in each $\mathfrak{N}$. So $G_2$ is strongly minimal, and each coset has rank $1$ too. The quotient $G/G_2$ is a copy of $G_2$.

   *The result.* There are infinitely many cosets of $G_2$, so $\operatorname{MR}(G) \geq 2$. Of two disjoint definable sets, one lies in finitely many cosets, so its rank is at most $1$. So $\operatorname{MR}(G) = 2$ and $\operatorname{MD}(G) = 1$. By part 1 of @thm:morr-chains, $G$ is connected. The same automorphisms with a countable $W$ show that there are countably many $1$-types over a countable set, so $G$ is ω-stable.
:::

## Types over a model are definable

The degree of a connected group is $1$. The proof lets the group act on types, and it needs a lemma that says that a type over a model can be handled by formulas. Chapter 12 uses this lemma again.

::: lemma lem:morr-type-definable (Types are definable)
Let $\mathfrak{M}$ be a model of an ω-stable theory, let $p \in S_n(M)$, and let $\varphi(x, y)$ be an $\mathcal{L}$-formula. Then the set $\{b : \varphi(x, b) \in p\}$ is definable in $\mathfrak{M}$.
:::

::: proof
Write $\varphi^0$ for $\varphi$ and $\varphi^1$ for $\neg \varphi$. Let $\theta(x)$ be a formula over $M$. We say that $\theta$ *has a tree of height $h$* if there are tuples $b_s$ in $M$ for the binary strings $s$ of length less than $h$ with this property. For each binary string $t = t_0 t_1 \cdots t_{h-1}$ the formula
$$ \theta(x) \wedge \bigwedge_{i < h} \varphi^{t_i}(x, b_{t_0 \cdots t_{i-1}}) $$
has a solution. This is a first-order condition on the parameters of $\theta$. Height $0$ means that $\theta$ has a solution.

*Heights are bounded.* Suppose that the formula $x = x$ has a tree of each height. By compactness (@thm:lsk-compactness) some elementary extension contains tuples $b_s$ for all finite binary strings $s$ such that the condition holds for each $h$. Let $A$ be the countable set of their entries. For each infinite binary sequence $f$ the formulas along $f$ form a partial type over $A$. Two different sequences give contradictory formulas at the first place where they differ. So $S_n(A)$ has at least $2^{\aleph_0}$ elements, against @lem:morr-stable-tuples.

So each $\theta \in p$ has a largest height $R(\theta)$. Choose $\theta \in p$ such that $h = R(\theta)$ is as small as possible. We claim that
$$ \varphi(x, b) \in p \iff \theta \wedge \varphi(x, b) \text{ has a tree of height } h . $$
The right side is a formula in $b$ with the parameters of $\theta$, so the claim proves the lemma. If $\varphi(x, b) \in p$, then $\theta \wedge \varphi(x, b)$ is in $p$, so $R(\theta \wedge \varphi(x, b)) \geq h$. If $\varphi(x, b) \notin p$, then $\theta \wedge \neg \varphi(x, b)$ is in $p$ and has a tree of height $h$. If $\theta \wedge \varphi(x, b)$ had one as well, then the two trees with $b$ at the root would form a tree of height $h + 1$ for $\theta$, a contradiction.
:::

::: proposition prop:morr-connected-degree (Connected groups have degree 1)
Let $G$ be a connected group that is definable in a model of an ω-stable theory. Then $\operatorname{MD}(G) = 1$. So for each definable group $G$ the degree $\operatorname{MD}(G)$ is $\operatorname{MD}(G^\circ)$ times the index of $G^\circ$, which is this index.
:::

::: proof
We may take the model $\mathfrak{M}$ to be $\aleph_0$-saturated. Let $\alpha = \operatorname{MR}(G)$. By part 3 of @prop:morr-type-formula finitely many types in $S_n(M)$ contain the formula of $G$ and have rank $\alpha$, and their number is $\operatorname{MD}(G)$.

*The group fixes these types.* For $g \in G$ and such a type $p$ let $gp$ be the set of the formulas $\psi(x)$ with $\psi(gx) \in p$. If $a$ realizes $p$, then $ga$ realizes $gp$. The map $x \mapsto gx$ is a definable bijection of $G$, so $gp$ is again one of these types. So $G$ acts on a finite set, and the stabilizer $\operatorname{Stab}(p) = \{g : gp = p\}$ has finite index in $G$. For an $\mathcal{L}$-formula $\varphi(x, y)$ let
$$ S_\varphi = \{g \in G : \varphi(hx, b) \in p \iff \varphi(hgx, b) \in p \text{ for all } h \in G \text{ and all } b\} . $$
By @lem:morr-type-definable, applied to the formula $\varphi(zx, y)$ with the parameters $(z, y)$, the set $S_\varphi$ is definable. It is a subgroup: for a product $gg'$ use the condition of $g'$ at $hg$, and for $g^{-1}$ use the condition of $g$ at $hg^{-1}$. The intersection of all $S_\varphi$ is $\operatorname{Stab}(p)$. By part 3 of @thm:morr-chains, $\operatorname{Stab}(p)$ is definable. Since $G$ is connected, $\operatorname{Stab}(p) = G$. In the same way $pg = p$ for all $g \in G$, where $\psi(x) \in pg$ if and only if $\psi(xg) \in p$.

*An order.* Suppose that there are two such types $p \neq q$. Let $X \subseteq G$ be definable over $M$ with its formula in $p$ and not in $q$. We choose $a_0, b_0, a_1, b_1, \dots$ in $G$ one after the other such that
$$ b_j a_i \in X \iff j < i . $$
Let $b_0, \dots, b_{i-1}$ be given. Since $b_j p = p$, the formula $b_j x \in X$ is in $p$ for each $j < i$. The conjunction of these formulas has a solution $a_i$ in $G$. Then let $a_0, \dots, a_j$ be given. Since $q a_i = q$, the formula $x a_i \in X$ is not in $q$ for $i \leq j$. So the conjunction of the formulas $x a_i \notin X$ is in $q$, and it has a solution $b_j$.

*Too many types.* By compactness some elementary extension contains elements $a_r, b_r$ for $r \in \mathbb{Q}$ with $b_s a_r \in X$ if and only if $s < r$. Let $A$ consist of all $b_s$ and of the parameters of $X$. For each real number $t \notin \mathbb{Q}$ the formulas $b_s x \in X$ for $s < t$ and $b_s x \notin X$ for $s > t$ form a partial type: finitely many of them are satisfied by $a_r$ for a rational $r$ close enough to $t$. For $t < t'$ some rational $s$ is between them, and the two types disagree on $b_s x \in X$. So there are $2^{\aleph_0}$ types over the countable set $A$, a contradiction. So $\operatorname{MD}(G) = 1$. The last statement follows from part 1 of @thm:morr-chains.
:::

Here the group turned two types into an order. Chapter 12 shows that stable theories have no formula that orders an infinite set in this way.

::: check chk:morr-groups

1. Let $V$ be an infinite vector space over $\mathbb{F}_2$, in the language of groups. Show that $V$ is connected although it has many subgroups of index $2$.
2. Find $G^\circ$, the rank and the degree of $G = \{(x, y) \in \mathbb{C}^* \times \mathbb{C}^* : x^2 = y^2\}$.
3. Where does the proof of @prop:morr-connected-degree use that both left and right translations fix the types?
:::
