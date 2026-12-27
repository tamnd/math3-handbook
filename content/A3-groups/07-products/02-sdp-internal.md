---
title: Internal direct products
---

A direct product is built from outside: we take two groups and form the pairs. Often a group is given first, and the question is whether it is a direct product of two of its subgroups. In $\mathbb{Z}/6$ take $H = \{0, 2, 4\}$ and $K = \{0, 3\}$. Every element of $\mathbb{Z}/6$ is a sum $h + k$ in exactly one way:
$$ 0 = 0 + 0, \quad 1 = 4 + 3, \quad 2 = 2 + 0, \quad 3 = 0 + 3, \quad 4 = 4 + 0, \quad 5 = 2 + 3 . $$
So $\mathbb{Z}/6$ looks like $H \times K \cong \mathbb{Z}/3 \times \mathbb{Z}/2$ from inside. This section finds the conditions for this.

## The definition

::: definition def:sdp-internal-direct (Internal direct product)
A group $G$ is the **internal direct product** of two subgroups $H$ and $K$ when

1. $H$ and $K$ are normal in $G$,
2. $H \cap K = \{e\}$, and
3. $HK = G$, that is, every element of $G$ is a product $hk$ with $h \in H$ and $k \in K$.
:::

::: lean def:sdp-internal-direct
:::

The direct product $G \times H$ of @def:sdp-direct-product is the internal direct product of its subgroups $G \times \{e\}$ and $\{e\} \times H$. Both are normal, as we saw in @sec:sdp-external, they meet only in $(e, e)$, and $(g, e)(e, h) = (g, h)$. The theorem below gives the converse.

::: lemma lem:sdp-commute (Normal subgroups that meet only in the identity)
Let $H$ and $K$ be normal subgroups of $G$ with $H \cap K = \{e\}$. Then $hk = kh$ for all $h \in H$ and $k \in K$.
:::

::: proof
Consider the commutator $c = h k h^{-1} k^{-1}$. Group it as $c = (h k h^{-1}) k^{-1}$. Since $K$ is normal, $h k h^{-1} \in K$, so $c \in K$. Group it as $c = h (k h^{-1} k^{-1})$. Since $H$ is normal, $k h^{-1} k^{-1} \in H$, so $c \in H$. Hence $c \in H \cap K = \{e\}$, and $hk = kh$.
:::

::: lean lem:sdp-commute
:::

::: theorem thm:sdp-internal-direct (Internal and external direct products)
Let $G$ be the internal direct product of $H$ and $K$. Then the map
$$ f \colon H \times K \to G, \qquad f(h, k) = hk $$
is an isomorphism. Every element of $G$ is a product $hk$ with $h \in H$ and $k \in K$ in exactly one way.
:::

::: proof
The map $f$ is a homomorphism. By @lem:sdp-commute we may move $k_1$ past $h_2$:
$$ f(h_1, k_1) f(h_2, k_2) = h_1 k_1 h_2 k_2 = h_1 h_2 k_1 k_2 = f(h_1 h_2, k_1 k_2) . $$
The map is onto, since $HK = G$. Its kernel is the set of the pairs with $hk = e$, that is, $h = k^{-1}$. Such an element lies in $H \cap K = \{e\}$, so $h = k = e$, and $f$ is injective. A bijective homomorphism is an isomorphism. The uniqueness of the factors is the injectivity of $f$.
:::

::: lean thm:sdp-internal-direct
:::

For finite groups we can replace the third condition by a count. If $H$ and $K$ are normal with $H \cap K = \{e\}$, then $|HK| = |H| \cdot |K|$ by the product formula (@prop:cos-product-formula). So $HK = G$ exactly when $|H| \cdot |K| = |G|$.

Each condition of the definition is needed. In $S_3$ the subgroups $A_3 = \langle (1\ 2\ 3) \rangle$ and $K = \langle (1\ 2) \rangle$ meet in $\{e\}$, and $|A_3| \cdot |K| = 6$, so $A_3 K = S_3$. But $K$ is not normal, and $S_3$ is not abelian, so it is not isomorphic to $\mathbb{Z}/3 \times \mathbb{Z}/2$. The left panel of @fig:sdp-opening in the introduction shows $\mathbb{Z}/3 \times \mathbb{Z}/2$, and the right panel shows $S_3$. The next section finds a product that fits $S_3$.

## Examples

::: example ex:sdp-internal (Internal direct products)
1. The Klein four-group $V_4 = \{e, a, b, c\}$ of @def:grp-klein-four is abelian, so every subgroup is normal. The subgroups $\langle a \rangle$ and $\langle b \rangle$ meet in $\{e\}$, and their product has $2 \cdot 2 = 4$ elements. So $V_4 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$. The pair $\langle a \rangle$, $\langle c \rangle$ works too, so the factors are not determined by the group.
2. In $\mathbb{Z}/6$, the subgroups $\{0, 2, 4\} \cong \mathbb{Z}/3$ and $\{0, 3\} \cong \mathbb{Z}/2$ meet in $\{0\}$, and $3 \cdot 2 = 6$. This is $\mathbb{Z}/6 \cong \mathbb{Z}/3 \times \mathbb{Z}/2$ again, as in @thm:sdp-crt.
3. The cyclic group $\mathbb{Z}/4$ is not an internal direct product of two proper subgroups. Its only subgroup of order 2 is $\{0, 2\}$, and two subgroups of order 2 would have to meet in $\{0\}$.
4. Let $G$ be abelian of order $mn$ with $\gcd(m, n) = 1$. Put $H = \{g : g^m = e\}$ and $K = \{g : g^n = e\}$. Then $G$ is the internal direct product of $H$ and $K$ (@exr:sdp-coprime-split). Chapter 8 starts from this splitting.
:::

## The hexagon

The dihedral group $D_6$ of the regular hexagon has 12 elements: the turns $e, r, \dots, r^5$ and the reflections $s, rs, \dots, r^5 s$ (@thm:grp-dihedral-elements). We find two normal subgroups in it.

The half turn $r^3$ commutes with every element. It commutes with the turns, and $s r^3 = r^{-3} s = r^3 s$ by the rule $s r^k = r^{-k} s$ of @prop:grp-dihedral-relations, since $r^6 = e$. So $K = \{e, r^3\}$ is a normal subgroup of order 2.

Let $H = \{e, r^2, r^4, s, r^2 s, r^4 s\}$. The turns by $120$ and $240$ degrees and the three reflections in $H$ map the triangle of the corners $p_1, p_3, p_5$ onto itself. So $H$ is the group $D_3$ of this triangle, and $D_3 \cong S_3$ by its action on the three corners. The subgroup $H$ has index 2 in $D_6$, so it is normal by @prop:hom-index-two. Finally $r^3 \notin H$, so $H \cap K = \{e\}$, and $|H| \cdot |K| = 12$.

::: proposition prop:sdp-hexagon (The group of the hexagon)
$D_6 \cong S_3 \times \mathbb{Z}/2$. The factor $S_3$ is the group of the triangle $p_1 p_3 p_5$, and the factor $\mathbb{Z}/2$ is generated by the half turn.
:::

The proof is the count above with @thm:sdp-internal-direct. The same argument works for $D_n$ with $n = 2m$ and $m$ odd (@exr:sdp-dihedral-product). For $D_4$ it fails. Every subgroup of order 4 in $D_4$ contains the half turn $r^2$, and the only normal subgroup of order 2 is $\{e, r^2\}$. In fact $D_4$ is not a direct product of two proper subgroups at all (@chk:sdp-internal).

::: check chk:sdp-internal
1. In $\mathbb{Z}/12$, show that $\langle 4 \rangle$ and $\langle 3 \rangle$ give an internal direct product. Which product of cyclic groups is it?
2. Write $U(8) = \{1, 3, 5, 7\}$ as the internal direct product of two subgroups of order 2.
3. Explain why $D_4$ is not isomorphic to $H \times K$ for any groups $H$ of order 4 and $K$ of order 2.
:::
