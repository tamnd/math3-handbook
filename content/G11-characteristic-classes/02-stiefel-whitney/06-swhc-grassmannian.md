---
title: The cohomology of the Grassmannian
---

The classes $w_i = w_i(\gamma_k)$ lie in $H^*(\operatorname{Gr}_k)$, where $\operatorname{Gr}_k = \operatorname{Gr}_k(\mathbb{R}^\infty)$. This section shows that they generate this ring freely. Then each characteristic class of bundles of rank $k$ with coefficients in $\mathbb{Z}/2$ is a polynomial in the Stiefel-Whitney classes. The proof compares two counts in each degree $n$: the monomials in $w_1, \dots, w_k$ of degree $n$, and the cells of $\operatorname{Gr}_k$ of dimension $n$.

## Two counts of partitions

A *partition* of $n \geq 0$ is a sequence of integers $\lambda_1 \geq \lambda_2 \geq \cdots \geq \lambda_r \geq 1$ with the sum $n$. The $\lambda_j$ are its *parts*, and $r$ is the number of parts. The empty sequence is the one partition of $0$. Let $p_k(n)$ be the number of partitions of $n$ into parts that are at most $k$.

::: lemma lem:swhc-partitions (Two counts of partitions) {lean="none: Mathlib has Nat.Partition, but not this statement"}
Let $n, k \geq 0$.

1. The number of partitions of $n$ into at most $k$ parts is $p_k(n)$.
2. Give $w_i$ the degree $i$. The number of monomials $w_1^{\beta_1} \cdots w_k^{\beta_k}$ of degree $\beta_1 + 2 \beta_2 + \cdots + k \beta_k = n$ is $p_k(n)$.
:::

::: proof

1. For a partition $\lambda$ with $r$ parts let $\lambda'_i$ be the number of indices $j$ with $\lambda_j \geq i$, for $1 \leq i \leq \lambda_1$. Since the parts decrease, $\lambda'_i \geq j$ holds exactly if $\lambda_j \geq i$. The numbers $\lambda'_i$ decrease, and their sum is $n$, since $\lambda_j$ is the number of $i$ with $i \leq \lambda_j$. So $\lambda'$ is a partition of $n$ with $\lambda_1$ parts, and its largest part is $\lambda'_1 = r$. The equivalence gives $\lambda''_j = \# \{ i : \lambda'_i \geq j \} = \# \{ i : \lambda_j \geq i \} = \lambda_j$, so $\lambda \mapsto \lambda'$ is its own inverse. It sends the partitions with at most $k$ parts onto those with largest part at most $k$.
2. A partition with parts at most $k$ is given by the numbers $\beta_i$ of its parts equal to $i$, for $1 \leq i \leq k$. These are any numbers $\beta_i \geq 0$ with $\sum_i i \beta_i = n$, and they are the exponents of exactly one monomial of degree $n$.
:::

For $n = 4$ and $k = 2$ the partitions with at most two parts are $4$, $3 + 1$ and $2 + 2$. The partitions with parts at most $2$ are $2 + 2$, $2 + 1 + 1$ and $1 + 1 + 1 + 1$. The monomials are $w_2^2$, $w_1^2 w_2$ and $w_1^4$.

## The theorem

::: theorem thm:swhc-grassmannian (The cohomology of the Grassmannian) {lean="none: Mathlib has no singular cohomology and no Grassmannian"}
Let $k \geq 1$, and let $g \colon (\mathbb{R}P^\infty)^k \to \operatorname{Gr}_k$ classify $\mathrm{pr}_1^* \gamma \oplus \cdots \oplus \mathrm{pr}_k^* \gamma$.

1. $H^*(\operatorname{Gr}_k) = \mathbb{Z}/2[w_1, \dots, w_k]$, a polynomial ring on the classes $w_i = w_i(\gamma_k)$ of degree $i$.
2. The map $g^*$ is injective and sends $w_i$ to $e_i(a_1, \dots, a_k)$. Its image is the ring of symmetric polynomials in $a_1, \dots, a_k$.
:::

The plan of the proof is as follows.

1. The map $g^*$ is injective, and it sends $w_i$ to $e_i(a)$.
2. Uniqueness for symmetric polynomials makes the monomials in the $w_i$ independent.
3. Cellular cohomology bounds $\dim H^n(\operatorname{Gr}_k)$ by the number of cells.
4. The two counts of partitions agree, so the monomials span.

::: proof
*Step 1.* The proof of @prop:swhc-unique shows that $g^*$ is injective. By @thm:swhc-axioms, $g^* w(\gamma_k) = w(\bigoplus_i \mathrm{pr}_i^* \gamma) = \prod_i (1 + a_i)$. So $g^* w_i = e_i(a_1, \dots, a_k)$.

*Step 2.* Give the variable $s_i$ the degree $i$, and let $\phi \colon \mathbb{Z}/2[s_1, \dots, s_k] \to H^*(\operatorname{Gr}_k)$ be the ring map with $\phi(s_i) = w_i$. It exists, since $H^*(\operatorname{Gr}_k)$ is commutative by @thm:cup-commutative. It keeps degrees. Suppose that $\phi(P) = 0$. Then $P(e_1(a), \dots, e_k(a)) = g^* \phi(P) = 0$. By @lem:swhc-rp-products this is an equation in the polynomial ring $\mathbb{Z}/2[a_1, \dots, a_k]$. The uniqueness part of @lem:swhc-symmetric gives $P = 0$. So $\phi$ is injective. By part 2 of @lem:swhc-partitions, its image in degree $n$ has the dimension $p_k(n)$.

*Step 3.* By part 2 of @prop:coh-cellular, $H^n(\operatorname{Gr}_k)$ is isomorphic to the $n$-th cohomology group of the cochain complex $\operatorname{Hom}(C^{\mathrm{CW}}_\bullet(\operatorname{Gr}_k), \mathbb{Z}/2)$. By part 1 of @lem:cell-skeleta, the group $C^{\mathrm{CW}}_n$ is free abelian with one basis element for each cell of dimension $n$. By @thm:clsp-schubert and @cor:clsp-cell-count, there are finitely many such cells. Their number is the number of partitions of $n$ into at most $k$ parts, which is $p_k(n)$ by part 1 of @lem:swhc-partitions. So $\operatorname{Hom}(C^{\mathrm{CW}}_n, \mathbb{Z}/2)$ has the dimension $p_k(n)$ over $\mathbb{Z}/2$. The cohomology group is a quotient of a subspace of it, so $\dim H^n(\operatorname{Gr}_k) \leq p_k(n)$.

*Step 4.* In degree $n$ the image of $\phi$ is a subspace of dimension $p_k(n)$ in a space of dimension at most $p_k(n)$. So $\phi$ is onto in each degree, and it is an isomorphism. This is part 1. By part 1 and Step 1, the image of $g^*$ is the set of polynomials in $e_1(a), \dots, e_k(a)$. Each such polynomial is symmetric, and by the existence part of @lem:swhc-symmetric each symmetric polynomial is one of them. This is part 2.
:::

The proof also shows that $\dim H^n(\operatorname{Gr}_k)$ is the number of cells of dimension $n$. For $k = 2$ the dimensions in the degrees $0, 1, 2, 3, 4, 5$ are $1, 1, 2, 2, 3, 3$.

## All the classes

::: corollary cor:swhc-all-classes (Each class is a polynomial in the Stiefel-Whitney classes) {lean="none: Mathlib has no singular cohomology and no Stiefel-Whitney classes"}
Let $c$ be a characteristic class of bundles of rank $k$, of degree $n$, with coefficients in $\mathbb{Z}/2$. There is exactly one polynomial $P$ in $s_1, \dots, s_k$, homogeneous of degree $n$ with $s_i$ of degree $i$, such that $c(E) = P(w_1(E), \dots, w_k(E))$ for each bundle $E$ of rank $k$ over a base.
:::

::: proof
The rule $E \mapsto P(w_1(E), \dots, w_k(E))$ is a characteristic class for each such $P$. It depends only on the isomorphism class of $E$, and it is natural, since $f^*$ is a ring map and each $w_i$ is natural. By @prop:clsp-classes-yoneda two characteristic classes are equal exactly if their values at $\gamma_k$ are equal. By @thm:swhc-grassmannian, $c(\gamma_k) = P(w_1, \dots, w_k)$ for exactly one homogeneous $P$ of degree $n$.
:::

So the Stiefel-Whitney classes are all the characteristic classes of real bundles with coefficients in $\mathbb{Z}/2$. In degree $2$ for $k \geq 2$, for example, there are four: $0$, $w_1^2$, $w_2$ and $w_1^2 + w_2$. Other coefficients, and bundles with an orientation, give more classes. Later chapters build them.

::: check chk:swhc-grassmannian

1. List the partitions of $5$ into at most $3$ parts and the monomials in $w_1, w_2, w_3$ of degree $5$. Do the two numbers agree?
2. For $k = 2$, write $g^*(w_1^2 + w_2)$ as a polynomial in $a_1$ and $a_2$.
3. Which characteristic classes of degree $3$ with coefficients in $\mathbb{Z}/2$ do bundles of rank $2$ have?
:::
