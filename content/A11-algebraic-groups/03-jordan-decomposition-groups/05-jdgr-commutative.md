---
title: Commutative groups
---

In $B_2$ the semisimple part is not a morphism, and the set $(B_2)_s$ is not closed (@ex:jdgr-borel). In a commutative group both problems go away. There is one basis in which all elements are upper triangular and all semisimple parts are diagonal. Then $g_s$ is the diagonal part of $g$, and the group splits as a product.

## A basis for a commutative group

::: lemma lem:jdgr-common-basis (A basis for commuting operators) {lean="none: Mathlib has the joint generalized eigenspaces of a commuting family, but not a common triangular basis in which the semisimple parts are diagonal"}
Let $V \neq 0$ be a finite-dimensional space over $k$, and let $\Gamma$ be a set of invertible operators on $V$ that commute with each other.

1. There is a vector $v \neq 0$ that is an eigenvector of each element of $\Gamma$.
2. There is a basis of $V$ in which each $T \in \Gamma$ has an upper triangular matrix and its semisimple part $T_s$ has a diagonal matrix. In this basis $T_s$ is the diagonal part of $T$.
:::

::: proof
*Part 1.* This extends @prop:inv-common-eigenvector to sets of operators. Among the nonzero subspaces of $V$ that are stable under each $T \in \Gamma$, choose one, $E$, of the least dimension. Let $T \in \Gamma$. Since $k$ is algebraically closed, $T|_E$ has an eigenvalue $\lambda$, so $E' = E \cap \ker(T - \lambda)$ is not $0$. Each $T' \in \Gamma$ commutes with $T$, so it keeps $\ker(T - \lambda)$ (@prop:inv-commuting-eigenspaces), and hence it keeps $E'$. By the choice of $E$ we get $E' = E$, so $T$ is the scalar $\lambda$ on $E$. This holds for each $T \in \Gamma$, so each nonzero $v \in E$ is a common eigenvector.

*A common triangular basis.* We show first that there is a basis in which each $T \in \Gamma$ is upper triangular. We use induction on $\dim V$. Let $v_1$ be as in part 1, and let $L = kv_1$. Each $T \in \Gamma$ keeps $L$, so it induces an operator $\bar{T}$ on $V/L$, and these operators commute. By induction, $V/L$ has a basis $\bar{v}_2, \dots, \bar{v}_m$ in which each $\bar{T}$ is upper triangular. Lift $\bar{v}_i$ to $v_i \in V$. Then $Tv_i \in \operatorname{span}(v_1, \dots, v_i)$ for each $i$, as in the proof of @thm:inv-triangularization.

*Part 2.* For $T, T' \in \Gamma$ the operator $T_s$ is a polynomial in $T$ (@thm:minp-jordan-chevalley), and $T'_s$ is a polynomial in $T'$. So the operators $T_s$ with $T \in \Gamma$ commute with each other and with all of $\Gamma$. Their span $S$ in $\operatorname{End}(V)$ has finite dimension. Choose $T_1, \dots, T_m \in \Gamma$ such that $(T_1)_s, \dots, (T_m)_s$ span $S$.

We split $V$ into the common eigenspaces of $(T_1)_s, \dots, (T_m)_s$. The space $V$ is the direct sum of the eigenspaces of $(T_1)_s$. Each of them is stable under $(T_2)_s, \dots, (T_m)_s$ and under $\Gamma$, by @prop:inv-commuting-eigenspaces. The restriction of a semisimple operator to a stable subspace is semisimple (@lem:jdgr-locally-finite, part 3). So we can split each eigenspace of $(T_1)_s$ into the eigenspaces of $(T_2)_s$, and so on. We get

$$V = V_1 \oplus \dots \oplus V_r,$$

where each $V_j \neq 0$ is stable under $\Gamma$, and each $(T_i)_s$ is a scalar on each $V_j$. Then each element of $S$ is a scalar on each $V_j$.

Apply the common triangular basis to the commuting operators $T|_{V_j}$ with $T \in \Gamma$, for each $j$, and put the bases of $V_1, \dots, V_r$ together. In this basis each $T \in \Gamma$ is block diagonal with upper triangular blocks, so it is upper triangular. Each $T_s$ is block diagonal with scalar blocks, so it is diagonal. The operator $T_u = T_s^{-1}T$ is upper triangular. It is unipotent, so its eigenvalues, which are its diagonal entries, are all $1$. So $T = T_sT_u$ has the same diagonal entries as $T_s$, and $T_s$ is the diagonal part of $T$.
:::

The lemma needs the semisimple parts in part 2. A common triangular basis does not give diagonal semisimple parts on its own. For example, in the basis $e_1, e_2$ the matrix with the rows $(1, 1)$ and $(0, 2)$ is triangular. Its eigenvalues $1$ and $2$ are distinct, so its semisimple part is the matrix itself, which is not diagonal.

## The splitting

Let $\delta \colon B_n \to D_n$ map an upper triangular matrix to its diagonal part. It is a morphism, since its entries are coordinate functions. It is a homomorphism, since for upper triangular $b$ and $c$ we have $(bc)_{ii} = \sum_l b_{il}c_{li} = b_{ii}c_{ii}$: a term with $l \neq i$ has $l < i$ or $l > i$, and then $c_{li} = 0$ or $b_{il} = 0$.

::: proposition prop:jdgr-commutative (Commutative groups split) {lean="none: Mathlib has no group objects in the category of varieties as sets of points"}
Let $G$ be a commutative algebraic group.

1. The maps $\pi_s \colon g \mapsto g_s$ and $\pi_u \colon g \mapsto g_u$ are homomorphisms of algebraic groups $G \to G$.
2. The sets $G_s$ and $G_u$ are closed subgroups of $G$, and $G_u$ is a unipotent group.
3. The map $\mu \colon G_s \times G_u \to G$, $(s, u) \mapsto su$, is an isomorphism of algebraic groups, with the inverse $g \mapsto (g_s, g_u)$.
4. If $G$ is connected, then $G_s$ and $G_u$ are connected, and $\dim G = \dim G_s + \dim G_u$.
:::

::: proof
*A triangular form.* By @prop:lnag-embedding there is a rational module $(V, r)$ such that $r$ is an isomorphism of $G$ onto a closed subgroup of $\mathrm{GL}(V)$. By @thm:jdgr-jordan, part 2, $r(g_s) = r(g)_s$ and $r(g_u) = r(g)_u$. So we can replace $G$ by $r(G)$. The elements of $G$ commute, so @lem:jdgr-common-basis, part 2, gives a basis of $V$. After the change of basis, which is an automorphism of $\mathrm{GL}_n$ and keeps the Jordan decomposition, we have $G \subseteq B_n$, and $g_s = \delta(g)$ for all $g \in G$.

*Part 1.* The map $\pi_s$ is the restriction of the morphism $\delta$ to $G$, and its values lie in $G$ by @thm:jdgr-jordan, part 3. The morphism $\delta|_G$ has its values in the closed subvariety $G$, so it is a morphism $G \to G$, and it is a homomorphism. So $\pi_s \colon G \to G$ is a homomorphism of algebraic groups. The map $\pi_u(g) = \pi_s(g)^{-1}g$ is a morphism, as a product of morphisms. It is a homomorphism because $G$ is commutative:

$$(gh)_u = (gh)_s^{-1}gh = g_s^{-1}h_s^{-1}gh = (g_s^{-1}g)(h_s^{-1}h) = g_uh_u.$$

*Part 2.* An element $g$ is unipotent exactly when $g_s = e$, since $g = g_sg_u$. So $G_u = \ker \pi_s$. In the same way $G_s = \ker \pi_u$. The kernel of a homomorphism of algebraic groups is a closed subgroup, as the inverse image of the closed point $e$. The elements of $G_u$ are unipotent in $G$, so they are unipotent matrices, and $G_u$ is a unipotent group by @thm:jdgr-jordan, part 3.

*Part 3.* The map $\mu$ is the restriction of the multiplication of $G$, so it is a morphism. It is a homomorphism because $G$ is commutative. The map $\nu \colon g \mapsto (g_s, g_u)$ is a morphism $G \to G_s \times G_u$ by part 1, since $g_s$ is semisimple and $g_u$ is unipotent. We have $\mu(\nu(g)) = g_sg_u = g$. Let $s \in G_s$ and $u \in G_u$. Then $su = us$, the matrix $s$ is diagonalizable and $u$ is unipotent. By the uniqueness in @lem:tnag-jordan, $(su)_s = s$ and $(su)_u = u$. So $\nu(\mu(s, u)) = (s, u)$, and $\nu$ is the inverse of $\mu$.

*Part 4.* The image of an irreducible space under a continuous map is irreducible. So $G_s = \pi_s(G)$ and $G_u = \pi_u(G)$ are irreducible when $G$ is. The dimension of a product of varieties is the sum of the dimensions, and $\mu$ is an isomorphism.
:::

The groups $G_s$ and $G_u$ do not depend on the embedding, since they are defined by @def:jdgr-semisimple-unipotent. So neither do the maps $\pi_s$ and $\pi_u$. For a commutative group the diagonal part is the semisimple part, but only in the basis of @lem:jdgr-common-basis. In the standard basis of $B_2$ the two differ, as @ex:jdgr-borel shows.

::: example ex:jdgr-gm-ga (A product of $\mathbb{G}_m$ and $\mathbb{G}_a$)
Let $G$ be the group of the matrices $g(a, b)$ with the rows $(a, b)$ and $(0, a)$, where $a \neq 0$. The product is

$$g(a, b)\,g(c, d) = g(ac, ad + bc),$$

which is symmetric in the two factors, so $G$ is commutative. The standard basis already has the properties of @lem:jdgr-common-basis: the matrix $g(a, b)$ is upper triangular, and its only eigenvalue is $a$. So $g(a, b)_s = a \cdot 1 = g(a, 0)$, and

$$g(a, b)_u = a^{-1}g(a, b) = g(1, b/a).$$

Hence $G_s = \{b = 0\} \cong \mathbb{G}_m$ and $G_u = \{a = 1\} \cong \mathbb{G}_a$, and $G \cong \mathbb{G}_m \times \mathbb{G}_a$. The unipotent part $g(1, b/a)$ lies on the line through $0$ and $(a, b)$, since the ratio $b/a$ is constant on that line (@fig:jdgr-commutative).
:::

::: figure fig:jdgr-commutative {fig=a11-jdgr-commutative width=0.65}
The group of @ex:jdgr-gm-ga, drawn as the plane of the pairs $(a, b)$ without the dashed line $a = 0$. The semisimple elements form the line $G_s = \{b = 0\}$, and the unipotent elements form the line $G_u = \{a = 1\}$. For $g = (2, 1.5)$ the semisimple part $g_s = (2, 0)$ lies below $g$, and the unipotent part $g_u = (1, 0.75)$ lies on the line through $0$ and $g$.
:::

The proposition fails for groups that are not commutative. In $B_2$ the set $U_2$ of unipotent elements is a closed subgroup, but the set of semisimple elements is not closed (@ex:jdgr-borel), and the product of two semisimple elements need not be semisimple. Section 3.7 returns to the sets $G_s$ and $G_u$ in a general group.

A commutative group whose elements are all semisimple is isomorphic to a closed subgroup of some $D_n$, by @lem:jdgr-common-basis. Chapter 4 studies such groups. It proves that such a group is a torus, that is, a group isomorphic to $\mathbb{G}_m^r$, when it is connected. With part 3, a connected commutative group is then the product of a torus and a connected unipotent group.

::: check chk:jdgr-commutative
1. Let $\operatorname{char} k \neq 3$. In the group of @ex:jdgr-gm-ga, write $g(3, 6)$ as the product of its semisimple and its unipotent part.
2. Let $\operatorname{char} k \neq 2$. In $B_2$, let $g$ have the rows $(1, 1)$ and $(0, 2)$, and let $h = \operatorname{diag}(2, 1)$. Show that $g$ and $h$ are semisimple, but $gh$ is not. So $\pi_s$ is not a homomorphism on $B_2$.
3. Let $G \subseteq \mathrm{GL}_3$ be the group of the block matrices $\operatorname{diag}(t, m)$, where $t \neq 0$ and $m$ has the rows $(1, a)$ and $(0, 1)$. Find $G_s$ and $G_u$.
:::
