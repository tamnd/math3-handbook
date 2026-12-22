---
title: Pontryagin duality
---

The dual $\hat G$ is an LCA group, so it has a dual $\hat{\hat G}$. Some of its elements are known at once. For $x \in G$ let
$$ e_x \colon \hat G \to \mathbb{T} , \qquad e_x(\chi) = \chi(x) . $$ {#eq:pont-evaluation}
This is a homomorphism by the definition of the product in $\hat G$. It is continuous, since $\chi \in W(\{x\}, \varepsilon)$ gives $|e_x(\chi) - 1| < \varepsilon$. So $e_x$ is a character of $\hat G$, and $e_{x+y} = e_x e_y$. The roles of $x$ and $\chi$ in $\chi(x)$ are exchanged, as in @fig:pont-double-dual.

::: figure fig:pont-double-dual {fig=n8-pont-double-dual width=0.95}
The values $\chi_k(j) = e^{2\pi i jk/8}$ for $\mathbb{Z}/8\mathbb{Z}$, each drawn as a hand that points in the direction $e^{2\pi i jk/8}$. The row $k = 3$ is the character $\chi_3$ of the group. The column $j = 2$ is the character $e_2$ of the dual group. The table is symmetric, and every character of the dual group is a column.
:::

::: theorem thm:pont-duality (Pontryagin duality)
Let $G$ be an LCA group. The map $x \mapsto e_x$ is an isomorphism of topological groups from $G$ onto $\hat{\hat G}$.
:::

This is the **Pontryagin duality theorem**. We prove it for the groups
$$ G = \mathbb{R}^n \times \mathbb{T}^m \times \mathbb{Z}^k \times F \qquad (F \text{ finite}) . $$ {#eq:pont-elementary}

::: proof
First let $G$ be one of the four groups of @thm:pont-dual-examples.

- $G = \mathbb{R}$. By the theorem $\xi \mapsto \chi_\xi$ identifies $\hat G$ with $\mathbb{R}$, and then $e_x$ is the function $\xi \mapsto e^{2\pi i x \xi}$. The theorem, applied to this second line, says that $x \mapsto e_x$ is an isomorphism of topological groups onto its dual.
- $G = \mathbb{T}$. Here $\hat G$ is $\mathbb{Z}$, and $e_\theta$ is the function $n \mapsto e^{in\theta}$. Part 3 of the theorem is the claim.
- $G = \mathbb{Z}$. Here $\hat G$ is $\mathbb{T}$, and $e_n$ is the function $\theta \mapsto e^{in\theta}$. Part 2 is the claim.
- $G = \mathbb{Z}/N\mathbb{Z}$. Here $\hat G$ is $\mathbb{Z}/N\mathbb{Z}$, and $e_j$ is the function $k \mapsto e^{2\pi i jk/N}$. Part 4 is the claim.

Suppose now that the claim holds for $G$ and $H$. By @prop:pont-dual-product, used twice, the dual of $\widehat{G \times H} \cong \hat G \times \hat H$ is $\hat{\hat G} \times \hat{\hat H}$. The pair $(e_x, e_y)$ corresponds to $e_{(x, y)}$, because $(\chi \otimes \psi)(x, y) = \chi(x) \psi(y)$. So the claim holds for $G \times H$. A finite abelian group is a product of cyclic groups, and @eq:pont-elementary follows by induction.
:::

For general $G$ we state the theorem without proof. Pontryagin proved it for compact and for discrete groups with a countable base [@pontryagin1934], and van Kampen for all LCA groups [@vankampen1935]. Weil's book has a proof for all groups by integration [@weil1940]. One classical proof reduces $G$ to simpler groups by the structure theorem: every LCA group has an open subgroup isomorphic to $\mathbb{R}^n \times K$ with $K$ compact. Another starts from inversion on $\hat G$.

Duality turns each statement about $G$ into one about $\hat G$. For example, @thm:pont-compact-discrete becomes an equivalence. If $\hat G$ is discrete, then $G \cong \hat{\hat G}$ is compact, and if $\hat G$ is compact, then $G$ is discrete. It also explains the sign in inversion. If $f$ and $\hat f$ are integrable, then
$$ \hat{\hat f}(e_x) = \int_{\hat G} \hat f(\chi) \, \overline{\chi(x)} \, d\chi = f(-x) $$ {#eq:pont-twice}
for almost every $x$. Two transforms give back $f$ up to a reflection, and four give back $f$.

## Subgroups and quotients

Let $H$ be a closed subgroup of $G$, and let $\pi \colon G \to G/H$ be the projection. The quotient $G/H$ is an LCA group: it is Hausdorff since $H$ is closed, and $\pi$ is open and continuous, so it maps compact neighbourhoods to compact neighbourhoods. The annihilator of $H$ is
$$ H^\perp = \{ \chi \in \hat G : \chi(x) = 1 \text{ for all } x \in H \} , $$ {#eq:pont-annihilator}
a closed subgroup of $\hat G$.

::: proposition prop:pont-subgroups (Subgroups and quotients)
Let $H$ be a closed subgroup of the LCA group $G$.

1. The map $\omega \mapsto \omega \circ \pi$ is an isomorphism of topological groups $\widehat{G/H} \cong H^\perp$.
2. The points of $G$ on which every $\chi \in H^\perp$ is $1$ are the points of $H$, so $(H^\perp)^\perp = H$ when we identify $\hat{\hat G}$ with $G$. Restriction of characters to $H$ gives an isomorphism $\hat G / H^\perp \cong \hat H$.
:::

::: proof
1. A character of $G$ that is $1$ on $H$ factors through $\pi$, and the factor is continuous by the quotient topology. So the map is a bijective homomorphism. For $K \subseteq G$ compact, $\omega \circ \pi \in W(K, \varepsilon)$ means $\omega \in W(\pi(K), \varepsilon)$. So the topologies agree if each compact $C \subseteq G/H$ is $\pi(K)$ for a compact $K$. Finitely many translates of the image of a compact neighbourhood $L$ of $0$ cover $C$, say those by $\pi(x_1), \dots, \pi(x_r)$. Then $K = \pi^{-1}(C) \cap \bigcup_i (x_i + L)$ is compact with $\pi(K) = C$.
2. This part uses @thm:pont-duality for the quotients, so it is proved here only as far as that theorem is. Let $x \notin H$. Then $\pi(x) \ne 0$, and by duality for $G/H$ some character $\omega$ has $\omega(\pi(x)) \ne 1$. So $\omega \circ \pi \in H^\perp$ is not $1$ at $x$, and the first claim holds. Now apply part 1 to the subgroup $H^\perp$ of $\hat G$. The dual of $\hat G / H^\perp$ is the annihilator $(H^\perp)^\perp = H$, where $x \in H$ is the character $\chi H^\perp \mapsto \chi(x)$. Taking duals again, we get from duality for $\hat G / H^\perp$ that this group is $\hat H$, and $\chi H^\perp$ corresponds to the restriction of $\chi$ to $H$.
:::

So a large subgroup has a small annihilator. @fig:pont-subgroups shows a finite case, where both parts are proved.

::: figure fig:pont-subgroups {fig=n8-pont-subgroups width=0.9}
Left: $G = \mathbb{Z}/12\mathbb{Z}$ on a circle and the subgroup $H = \{0, 3, 6, 9\}$ (filled). Right: the dual $\hat G = \mathbb{Z}/12\mathbb{Z}$ and the annihilator $H^\perp = \{0, 4, 8\}$ (filled). The quotient $G/H$ has $3$ elements, as many as $H^\perp$, and $\hat G/H^\perp$ has $4$, as many as $H$. The polygons join the points of one coset.
:::

::: example ex:pont-subgroups (Lattices)
Let $G = \mathbb{R}^n$ and let $L$ be a lattice. The character $e^{2\pi i x \cdot \xi}$ is $1$ on $L$ exactly when $\xi$ is in the dual lattice $L^*$ (@def:psum-lattice-dual), so $L^\perp = L^*$. The dual of the torus $\mathbb{R}^n / L$ is $L^*$, and the dual of $L$ is $\mathbb{R}^n / L^*$. For $n = 1$ and $L = \mathbb{Z}$ these are $\hat{\mathbb{T}} \cong \mathbb{Z}$ and $\hat{\mathbb{Z}} \cong \mathbb{T}$. The Poisson summation formula (@thm:psum-lattice) is the corresponding statement for functions: the sum of $f$ over $L$ is the sum of $\hat f$ over $L^\perp$, up to the factor of the measures.
:::

::: check chk:pont-duality
1. What are $e_x$ and the group law on the characters $e_x$ for $G = \mathbb{T}$?
2. Let $G = \mathbb{Z}$ and $H = 5\mathbb{Z}$. Find $H^\perp \subseteq \mathbb{T}$ and $\hat G / H^\perp$.
3. Is there an LCA group $G$ with $\hat G \cong \mathbb{Q}$, where $\mathbb{Q}$ has the discrete topology, and is it compact?
:::
