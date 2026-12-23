---
title: Sheaves on a basis
---

## Sheaves with values in rings

A presheaf $\mathcal{F}$ on a topological space $X$ has a set $\mathcal{F}(U)$ of *sections* for each open set $U$ and restriction maps $s \mapsto s|_V$ for $V \subseteq U$. It is a sheaf when sections on the sets of an open cover that agree on the intersections come from exactly one section on the union (@def:shv-sheaf). We also write $\Gamma(U, \mathcal{F})$ for $\mathcal{F}(U)$.

In a *sheaf of abelian groups* each $\mathcal{F}(U)$ is an abelian group, in a *sheaf of rings* it is a commutative ring with $1$, and restriction maps and morphisms consist of homomorphisms. A statement that does not say which values it means holds for all three.

The empty set has the cover with no sets at all. So the sheaf condition says that $\mathcal{F}(\varnothing)$ has exactly one element. For a sheaf of rings it is the zero ring, in which $0 = 1$.

The stalk $\mathcal{F}_x$ consists of the germs at $x$ (@def:shv-stalk), and we write $s_x$ for the germ of a section $s$. The stalks of a sheaf of rings are rings. A section is $0$ when all its germs are $0$ (@prop:shv-germs-equal), and a morphism of sheaves is an isomorphism exactly when it is bijective on each stalk (@thm:shv-stalks-iso).

## The definition on a basis

In Chapter 2 we will know the functions on some open sets of the spectrum of a ring $A$: on $D(f)$ they are the fractions $a/f^n$. For other open sets there is no such formula. The sets $D(f)$ form a basis, and $D(f) \cap D(g) = D(fg)$.

::: definition def:lrs-basis-sheaf (Sheaf on a basis) {lean="none: the definition uses sheaves on a basis together with their extension to all open sets, which this library has not stated yet"}
Let $\mathcal{B}$ be a [[topological-space|basis]] of the topology of $X$ that is closed under finite intersections: if $U, V \in \mathcal{B}$, then $U \cap V \in \mathcal{B}$. A **sheaf on a basis** $\mathcal{B}$ gives a set $\mathcal{F}(U)$ to each $U \in \mathcal{B}$ and a restriction map $\mathcal{F}(U) \to \mathcal{F}(V)$ to each inclusion $V \subseteq U$ of members of $\mathcal{B}$. The restriction to $U$ itself is the identity, restrictions compose, and the following holds.

For each cover $U = \bigcup_i U_i$ with $U, U_i \in \mathcal{B}$ and each family $s_i \in \mathcal{F}(U_i)$ with $s_i|_{U_i \cap U_j} = s_j|_{U_i \cap U_j}$ for all $i, j$, there is exactly one $s \in \mathcal{F}(U)$ with $s|_{U_i} = s_i$ for all $i$.

If the sets $\mathcal{F}(U)$ are abelian groups or rings and the restriction maps are homomorphisms, we speak of a sheaf of abelian groups or of rings on the basis.
:::

The space $X$ itself need not be in $\mathcal{B}$. The empty set is in $\mathcal{B}$ as soon as two members are disjoint, and then $\mathcal{F}(\varnothing)$ has one element.

::: example ex:lrs-interval-basis (Constants on intervals)
Let $\mathcal{B}$ consist of the empty set and the bounded open intervals of $X = \mathbb{R}$, and let $A$ be a set. Put $\mathcal{F}(I) = A$ for each interval $I \ne \varnothing$, with the identity as restriction map, and let $\mathcal{F}(\varnothing)$ be a point. This is a sheaf on $\mathcal{B}$. Indeed, let nonempty intervals $I_i$ cover $I$, with elements $a_i \in A$ such that $a_i = a_j$ if $I_i$ and $I_j$ meet. For a fixed index $l$, the union of the $I_i$ with $a_i = a_l$ and the union of the others are open and disjoint. Since $I$ is connected, the second one is empty.

A section on $W = (0, 1) \cup (2, 3)$ should be one element for each interval, so we want the value $A \times A$ there. The sheaf on $X$ that has these values is the constant sheaf $\underline{A}$ (@def:shv-constant).
:::

## Extension to all open sets

A section on $W$ will be a family of sections on basic sets inside $W$ that fit together, as in @fig:lrs-basis.

::: figure fig:lrs-basis {fig=g13-lrs-basis width=0.9}
An open set $W$ that is a union of three basic sets. A section over $W$ is a family of sections $s_i$ over the basic sets. On each intersection, which is a basic set again, the restrictions are equal.
:::

::: theorem thm:lrs-basis (A sheaf on a basis extends to one sheaf) {lean="none: the statement uses sheaves on a basis, which this library has not stated yet"}
Let $\mathcal{F}$ be a sheaf of sets, of abelian groups or of rings on a basis $\mathcal{B}$ of $X$ that is closed under finite intersections.

1. There are a sheaf $\mathcal{F}'$ on $X$ and isomorphisms $\iota_U : \mathcal{F}(U) \to \mathcal{F}'(U)$ for $U \in \mathcal{B}$ that commute with the restriction maps.
2. The stalk $\mathcal{F}'_x$ is the colimit of the $\mathcal{F}(U)$ over the $U \in \mathcal{B}$ with $x \in U$.
3. Let $\mathcal{G}$ be a sheaf on $X$, and let $\alpha_U : \mathcal{F}(U) \to \mathcal{G}(U)$ for $U \in \mathcal{B}$ be maps (homomorphisms, for groups or rings) that commute with the restriction maps. There is exactly one morphism $\varphi : \mathcal{F}' \to \mathcal{G}$ with $\varphi_U \circ \iota_U = \alpha_U$ for each $U \in \mathcal{B}$.
4. The pair $(\mathcal{F}', \iota)$ is unique up to a unique isomorphism.
:::

::: proof
*The construction.* For an open set $W$ let $\mathcal{F}'(W)$ be the set of all families $(s_U)$, with one $s_U \in \mathcal{F}(U)$ for each $U \in \mathcal{B}$ with $U \subseteq W$, such that $s_U|_V = s_V$ whenever $V \subseteq U$. For $W' \subseteq W$ the restriction map keeps the entries with $U \subseteq W'$. For abelian groups or rings, $\mathcal{F}'(W)$ is a subgroup or a subring of a product.

*The values on the basis.* Let $W \in \mathcal{B}$ and $\iota_W(s) = (s|_U)_{U \subseteq W}$. A compatible family is determined by its entry at $U = W$, which can be any element of $\mathcal{F}(W)$. So $\iota_W$ is bijective, and it commutes with restrictions.

*The sheaf condition.* Let $W = \bigcup_i W_i$ be an open cover, and let $\sigma_i \in \mathcal{F}'(W_i)$ be families that agree on all $W_i \cap W_j$. Call $V \in \mathcal{B}$ *small* if $V \subseteq W_i$ for some $i$. For a small $V$ let $t_V$ be the entry of $\sigma_i$ at $V$. If also $V \subseteq W_j$, then $\sigma_j$ has the same entry at $V$, since $V \subseteq W_i \cap W_j$. So $t_V$ does not depend on $i$, and $t_V|_{V'} = t_{V'}$ for $V' \subseteq V$.

Let $U \in \mathcal{B}$ with $U \subseteq W$. Each $x \in U$ lies in a member of $\mathcal{B}$ inside some open set $U \cap W_i$. Hence the small sets $V \subseteq U$ cover $U$. For two of them, $V \cap V'$ is a small set in $\mathcal{B}$, and $t_V$ and $t_{V'}$ both restrict to $t_{V \cap V'}$. Since $\mathcal{F}$ is a sheaf on $\mathcal{B}$, there is exactly one $s_U \in \mathcal{F}(U)$ with $s_U|_V = t_V$ for all small $V \subseteq U$.

For $U' \subseteq U$ in $\mathcal{B}$, the section $s_U|_{U'}$ restricts to $t_V$ for each small $V \subseteq U'$, so it is $s_{U'}$. Hence $s = (s_U)$ is in $\mathcal{F}'(W)$. If $U \subseteq W_i$, then $U$ is small and $s_U = t_U$, so $s|_{W_i} = \sigma_i$. Any other section with these restrictions has entries that restrict to the $t_V$, so it is equal to $s$. This argument covers $W = \varnothing$ with the empty cover too, since $\mathcal{F}(\varnothing)$ has one element if $\varnothing \in \mathcal{B}$.

*The stalks.* Each open set around $x$ contains some $U \in \mathcal{B}$ around $x$. So each germ at $x$ comes from a section over such a $U$. If two sections over $U$ and $V$ in $\mathcal{B}$ have the same germ, they agree on a member of $\mathcal{B}$ around $x$ inside $U \cap V$. This is the description of the colimit in @prop:lim-filtered-set.

*Morphisms.* Let $s \in \mathcal{F}'(W)$ with the entries $s_U$. The sections $\alpha_U(s_U) \in \mathcal{G}(U)$ for $U \in \mathcal{B}$, $U \subseteq W$, agree on intersections, since these are in $\mathcal{B}$. The sets $U$ cover $W$. So there is exactly one $\varphi_W(s) \in \mathcal{G}(W)$ that restricts to them, and a morphism with the required property must have this value. For $W \in \mathcal{B}$ the section $\alpha_W(s_W)$ has these restrictions, so $\varphi_W \circ \iota_W = \alpha_W$. Sections of $\mathcal{G}$ with the same restrictions to the basic sets are equal. So the maps $\varphi_W$ commute with restrictions, and they are homomorphisms when the $\alpha_U$ are.

*Uniqueness.* Let $(\mathcal{F}'', \iota'')$ be another pair as in part 1. The last paragraph used only that $\mathcal{F}'$ is a sheaf with the values $\mathcal{F}(U)$ on the basis. So part 3 gives morphisms $\mathcal{F}' \to \mathcal{F}''$ and $\mathcal{F}'' \to \mathcal{F}'$ that respect the isomorphisms $\iota$. The two composites respect them too, so they are the identities by the uniqueness in part 3.
:::

From now on we write $\mathcal{F}$ for the extended sheaf too. @exr:lrs-basis-morphisms treats a basis that need not be closed under intersections, and @exr:lrs-basis-stalks compares the extension with sheafification.

::: example ex:lrs-two-point (The space with two points and one open point)
Let $X = \{s, \eta\}$ with the open sets $\varnothing$, $\{\eta\}$ and $X$. The point $\eta$ is open. The point $s$ is closed, and its only open neighbourhood is $X$. The sets $X$ and $\{\eta\}$ form a basis that is closed under intersections. Each cover of one of them by members of the basis contains the set itself, so the condition of @def:lrs-basis-sheaf is always true. Hence a sheaf of rings on $X$ is the same thing as a ring homomorphism
$$ \mathcal{F}(X) = R \longrightarrow K = \mathcal{F}(\{\eta\}) . $$
The stalks are $\mathcal{F}_s = R$ and $\mathcal{F}_\eta = K$. (F6 does this for sets in @prop:shv-sierpinski.)

Take a [[discrete-valuation-ring|discrete valuation ring]] $R$ with field of fractions $K$, for example $\mathbb{Z}_{(p)}$ in $\mathbb{Q}$, or the ring of all fractions $g/h$ in $K = k(t)$ with $h(0) \ne 0$. In the second case think of $s$ as the point $0$ and of $\eta$ as a tiny neighbourhood of $0$ without $0$. A rational function is a section over $\{\eta\}$, and it extends over $s$ when it has no pole at $0$.
:::

## Covers with finitely many sets

In Chapter 2 each cover of a basic set $D(f)$ has a finite subcover (@exr:prsp-basic-open).

::: proposition prop:lrs-finite-covers (Finite covers are enough) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{B}$ be a basis closed under finite intersections. Assume that each cover of a member of $\mathcal{B}$ by members of $\mathcal{B}$ has a finite subcover. If a rule $\mathcal{F}$ with restriction maps satisfies the condition of @def:lrs-basis-sheaf for all finite covers, then it is a sheaf on $\mathcal{B}$.
:::

::: proof
Let $U = \bigcup_{i \in I} U_i$ be a cover in $\mathcal{B}$, with sections $s_i$ that agree on overlaps. Choose a finite set $J \subseteq I$ such that the $U_j$ with $j \in J$ cover $U$. There is exactly one $s \in \mathcal{F}(U)$ with $s|_{U_j} = s_j$ for all $j \in J$. We must show that $s|_{U_i} = s_i$ for each $i \in I$. The sets $U_i \cap U_j$ with $j \in J$ are a finite cover of $U_i$ in $\mathcal{B}$, and on them $s$ restricts to $s_j|_{U_i \cap U_j} = s_i|_{U_i \cap U_j}$. So $s|_{U_i}$ and $s_i$ have the same restrictions to a finite cover, and they are equal.
:::

::: check chk:lrs-basis
1. In the proof of @thm:lrs-basis, find two places that use that $\mathcal{B}$ is closed under intersections.
2. Let $\mathcal{F}$ be the sheaf of @ex:lrs-interval-basis with $A = \mathbb{Z}$, and let $W$ be the set of the real numbers that are not integers. What is $\mathcal{F}(W)$?
3. On the space of @ex:lrs-two-point, for which ring homomorphisms $R \to K$ is the sheaf a constant sheaf $\underline{A}$?
4. Can the ring $\mathcal{F}(X)$ of a sheaf of rings be the zero ring when $X \ne \varnothing$? What are the stalks then?
:::
