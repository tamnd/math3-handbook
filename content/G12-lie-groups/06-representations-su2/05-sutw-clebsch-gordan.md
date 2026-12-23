---
title: Tensor products
---

How does $V_m \otimes V_n$ split? We answer with explicit maps, and not only with a count. The tensor $p \otimes q$ is the polynomial $p(z)q(w)$ in the four variables $z_1, z_2, w_1, w_2$. So $V_m \otimes V_n$ is the space of the polynomials $P(z, w)$ that are homogeneous of degree $m$ in $z$ and of degree $n$ in $w$, with $(gP)(z, w) = P(g^{-1}z, g^{-1}w)$. Let
$$ \Omega = \frac{\partial}{\partial z_1}\frac{\partial}{\partial w_2} - \frac{\partial}{\partial z_2}\frac{\partial}{\partial w_1} . $$ {#eq:sutw-omega}

::: lemma lem:sutw-omega (The operator commutes with the group)
$\Omega(gP) = g(\Omega P)$ for all $g \in SL(2, \mathbb{C})$ and all polynomials $P(z, w)$.
:::

::: proof
Let $h = g^{-1}$. The chain rule gives $\frac{\partial}{\partial z_i}P(hz, hw) = \sum_k h_{ki}\frac{\partial P}{\partial z_k}(hz, hw)$, and the same for $w$. So
$$ \Omega(gP)(z, w) = \sum_{k,l} (h_{k1}h_{l2} - h_{k2}h_{l1}) \frac{\partial^2 P}{\partial z_k\,\partial w_l}(hz, hw) . $$
The bracket is $0$ for $k = l$, it is $\det h$ for $(k, l) = (1, 2)$ and $-\det h$ for $(2, 1)$. As $\det h = 1$, the sum is $(\Omega P)(hz, hw)$.
:::

For $0 \le r \le \min(m, n)$ we apply $\Omega$ to $P$ exactly $r$ times and then put $w = z$:
$$ T_r \colon V_m \otimes V_n \to V_{m+n-2r} , \qquad (T_rP)(z) = (\Omega^rP)(z, z) . $$ {#eq:sutw-transvectant}
Each application lowers both degrees by $1$, so the result has the degree $(m - r) + (n - r)$. By the lemma $T_r$ is a map of representations of $SU(2)$. $T_0(p \otimes q) = pq$ is the product, and $T_1(p \otimes q)$ is the Jacobian determinant of $p$ and $q$.

::: theorem thm:sutw-clebsch-gordan (Tensor products)
The map $P \mapsto (T_0P, T_1P, \dots, T_kP)$ with $k = \min(m, n)$ is an isomorphism of representations of $SU(2)$
$$ V_m \otimes V_n \cong V_{m+n} \oplus V_{m+n-2} \oplus \dots \oplus V_{|m-n|} . $$ {#eq:sutw-clebsch-gordan}
:::

::: proof
*No $T_r$ is $0$.* For $P = z_1^mw_2^n$ only the first product in @eq:sutw-omega contributes. So
$$ T_r(z_1^mw_2^n) = \frac{m!}{(m - r)!}\,\frac{n!}{(n - r)!}\,z_1^{m-r}z_2^{n-r} \ne 0 . $$

*The map is onto.* Let $U$ be the right side of @eq:sutw-clebsch-gordan and $J \subseteq U$ the image. Suppose that $J \ne U$. For an invariant scalar product on $U$ the complement $J^\perp$ is not $0$, so it contains an irreducible subspace $W$. The summands of $U$ have different dimensions, so $W$ is isomorphic to at most one of them. The projections of $W$ to all other summands are $0$ (@prop:sutw-schur). Hence $W$ is equal to one summand $V_{m+n-2r}$. By @lem:sutw-orthogonal the other summands are orthogonal to $W$, so $J \perp W$ means that $J$ is in the sum of the other summands. Then $T_r = 0$, which is false.

*The dimensions are equal.* With $k = \min(m, n)$ we get
$$ \sum_{r=0}^{k}(m + n - 2r + 1) = (k + 1)(m + n + 1 - k) = (m + 1)(n + 1) . $$
So the map is bijective.
:::

A9 has the splitting for modules of $\mathfrak{sl}_2$ (@thm:sltw-clebsch-gordan), found by a count of weights. The new part is the maps $T_r$. For characters the theorem says $\chi_m\chi_n = \chi_{m+n} + \chi_{m+n-2} + \dots + \chi_{|m-n|}$.

::: example ex:sutw-three-two ($V_3 \otimes V_2$)
$V_3 \otimes V_2 \cong V_5 \oplus V_3 \oplus V_1$, and $4 \cdot 3 = 12 = 6 + 4 + 2$. The products $p_i \otimes p_j$ have the weights $(3 - 2i) + (2 - 2j)$. In the rectangle of @fig:sutw-product they lie on diagonals, and the $12$ dots form three strings, one for each part.
:::

::: figure fig:sutw-product {fig=g12-sutw-product width=0.75}
The weights of $V_3 \otimes V_2$. The dot in the column $3 - 2i$ and the row $2 - 2j$ stands for $p_i \otimes p_j$, and its number is the sum. The three strings have the weights of $V_5$, $V_3$ and $V_1$. A string shows the count only: a weight vector of $V_3$ is a combination of several products of the same weight.
:::

::: example ex:sutw-one-one ($V_1 \otimes V_1$)
On $V_1 \otimes V_1$ the map $T_0$ is the product of two linear forms, and $T_1(p \otimes q)$ is the determinant of their coefficients. In terms of $p_0 = z_2$ and $p_1 = -z_1$ the parts have the orthonormal bases
$$ V_2 : \; p_0 \otimes p_0 , \;\; \tfrac{1}{\sqrt2}(p_0 \otimes p_1 + p_1 \otimes p_0) , \;\; p_1 \otimes p_1 ; \qquad V_0 : \; \tfrac{1}{\sqrt2}(p_0 \otimes p_1 - p_1 \otimes p_0) . $$
So $V_2 = \operatorname{Sym}^2 V_1$ and $V_0 = \Lambda^2 V_1$. In general the exchange of $z$ and $w$ changes the sign of $\Omega$. So on $V_m \otimes V_m$ the part $V_{2m-2r}$ is symmetric for even $r$ and alternating for odd $r$ (@exr:sutw-squares).
:::

For $n = m$ the last part is $V_0$. So there is a nonzero bilinear form on $V_m$ that the group keeps, and up to a factor it is $\Omega^m(p(z)q(w))$. Section 6.8 uses it.

::: pitfall pit:sutw-tensor (Not a tensor product of the groups)
$V_m \otimes V_n$ is reducible under $SU(2)$ if $m, n \ge 1$. The group $SU(2) \times SU(2)$ also acts on it, by $(g, h)(v \otimes w) = gv \otimes hw$. This representation is irreducible (@exr:sutw-so4). The theorem is about the subgroup of the pairs $(g, g)$.
:::

::: check chk:sutw-clebsch-gordan
1. Split $V_4 \otimes V_2$, and check the dimensions.
2. Compute $T_1$ and $T_2$ for $P = z_1^2w_2^2$ in $V_2 \otimes V_2$.
3. For which $m$ and $n$ does $V_m \otimes V_n$ contain $V_0$?
:::
