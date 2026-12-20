---
title: Products of rings
---

The theorem turns a quotient ring into a product of rings. This section studies products for their own sake. A product is built from its factors in a simple way, and its units, ideals and idempotents come from those of the factors. Conversely, an idempotent other than $0$ and $1$ splits a ring into a product.

## The product ring

::: definition def:rcrt-product-ring (Product of rings)
Let $R_1, \dots, R_k$ be rings. The **product of rings** $R_1 \times \dots \times R_k$ is the set of the tuples $(r_1, \dots, r_k)$ with $r_i \in R_i$, with the operations in each place:
$$ (r_i) + (s_i) = (r_i + s_i), \qquad (r_i)(s_i) = (r_i s_i) . $$
Its zero is $(0, \dots, 0)$ and its identity is $(1, \dots, 1)$.
:::

::: lean def:rcrt-product-ring
:::

The ring axioms hold in each place, so they hold for the tuples. The product is commutative when every factor is. The projection $\pi_i \colon (r_1, \dots, r_k) \mapsto r_i$ is an onto homomorphism, with kernel the tuples that have $0$ in place $i$.

A product has a universal property, as in A3 for groups. Homomorphisms $f_i \colon S \to R_i$ give one homomorphism
$$ f \colon S \to R_1 \times \dots \times R_k, \qquad f(s) = (f_1(s), \dots, f_k(s)) , $$
and every homomorphism into the product has this form, with $f_i = \pi_i \circ f$. The map $\varphi$ of @eq:rcrt-map is the case where the $f_i$ are the quotient maps.

A product of two nonzero rings is never a domain. In $R \times S$,
$$ (1, 0) \cdot (0, 1) = (0, 0) , $$
and neither factor is zero. So $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ has zero divisors, and $\mathbb{Q} \times \mathbb{Q}$ is not a field, although its two factors are fields.

## Units, ideals and idempotents

::: proposition prop:rcrt-units-product (Units, ideals and idempotents of a product)
Let $R_1, \dots, R_k$ be commutative rings, and let $P = R_1 \times \dots \times R_k$.

1. An element $(r_1, \dots, r_k)$ is a unit of $P$ exactly when each $r_i$ is a unit of $R_i$. So $P^\times = R_1^\times \times \dots \times R_k^\times$ as groups.
2. Every ideal of $P$ has the form $I_1 \times \dots \times I_k$, with $I_i$ an ideal of $R_i$.
3. An element $(e_1, \dots, e_k)$ is idempotent exactly when each $e_i$ is idempotent in $R_i$.
:::

::: proof
1. If $(r_i)(s_i) = (1, \dots, 1)$, then $r_i s_i = 1$ in each place, and conversely. The group operation on $P^\times$ is the product in each place, which is the product of the groups.
2. A product $I_1 \times \dots \times I_k$ of ideals is an ideal of $P$. Conversely, let $K$ be an ideal of $P$, and let $I_i = \pi_i(K)$. Each $I_i$ is an ideal of $R_i$, since $\pi_i$ is onto. Then $K \subseteq I_1 \times \dots \times I_k$, since each place of an element of $K$ lies in $I_i$. Let $\epsilon_i$ be the tuple with $1$ in place $i$ and $0$ elsewhere. For $(r_1, \dots, r_k)$ in $K$, the product $\epsilon_i (r_1, \dots, r_k)$ has $r_i$ in place $i$ and $0$ elsewhere, and it lies in $K$. Now let $(s_1, \dots, s_k)$ lie in $I_1 \times \dots \times I_k$. For each $i$ some element of $K$ has $s_i$ in place $i$, so the tuple with $s_i$ in place $i$ and $0$ elsewhere lies in $K$. The sum of these $k$ tuples is $(s_1, \dots, s_k)$, so it lies in $K$.
3. $(e_i)^2 = (e_i^2)$, which equals $(e_i)$ exactly when $e_i^2 = e_i$ in each place.
:::

::: lean prop:rcrt-units-product
:::

Part 2 gives the quotients and the maximal ideals. The quotient of $P$ by $I_1 \times \dots \times I_k$ is $R_1/I_1 \times \dots \times R_k/I_k$, by the first isomorphism theorem applied to the map that reduces each place. This quotient is a field exactly when one factor $R_i/I_i$ is a field and all the other factors are zero. So the maximal ideals of $R \times S$ are $M \times S$ and $R \times N$, with $M$ maximal in $R$ and $N$ maximal in $S$.

Part 3 counts the idempotents. A domain $D$ has only the idempotents $0$ and $1$: if $e^2 = e$, then $e(1 - e) = 0$, so $e = 0$ or $e = 1$. So a product of $k$ domains has exactly $2^k$ idempotents, the tuples of zeros and ones. @fig:rcrt-idempotents shows them for $\mathbb{Z}/30 \cong \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/5$.

::: figure fig:rcrt-idempotents {fig=a4-rcrt-idempotents width=0.8}
The eight idempotents of $\mathbb{Z}/30$ at the corners of a cube. The label $abc$ of a corner gives the remainders of the idempotent modulo $2$, $3$ and $5$, each $0$ or $1$. The corner $000$ is $0$ and the corner $111$ is $1$. The corners $100$, $010$ and $001$ are $15$, $10$ and $6$, the elements $e_i$ of the theorem.
:::

Each idempotent of $\mathbb{Z}/30$ is a sum of some of $15$, $10$ and $6$. For example $25 = 15 + 10$ sits at $110$, and $25^2 = 625 = 20 \cdot 30 + 25$.

## Splitting a ring

The idempotents $(1, 0)$ and $(0, 1)$ of $R \times S$ carry the two factors. The converse holds too: an idempotent splits a ring into two factors.

::: proposition prop:rcrt-idempotent-split (An idempotent splits a ring)
Let $R$ be a commutative ring, and let $e$ be an idempotent of $R$. Then $1 - e$ is idempotent, $e(1 - e) = 0$, and
$$ R \cong R/(1 - e) \times R/(e) . $$
The set $Re$ is a ring with identity $e$, isomorphic to $R/(1 - e)$. If $e \neq 0, 1$, both factors are nonzero. So $R$ is a product of two nonzero rings exactly when it has an idempotent other than $0$ and $1$.
:::

::: proof
We have $(1 - e)^2 = 1 - 2e + e^2 = 1 - e$ and $e(1 - e) = e - e^2 = 0$. The ideals $(e)$ and $(1 - e)$ are coprime, since $e + (1 - e) = 1$. Their product is $(e(1 - e)) = (0)$. So @thm:rcrt-crt gives $R \cong R/(1 - e) \times R/(e)$.

The map $R \to Re$, $r \mapsto re$, is additive and respects products, since $(rs)e = (re)(se)$ when $e^2 = e$. It sends $1$ to $e$, and $e$ is the identity of $Re$. It is onto, and its kernel is the set of $r$ with $re = 0$. Every element of $(1 - e)$ has $r(1 - e)e = 0$, and if $re = 0$ then $r = r(1 - e)$. So the kernel is $(1 - e)$, and $Re \cong R/(1 - e)$.

Let $e \neq 0, 1$. If $1 = r(1 - e)$, multiply by $e$ to get $e = r(1 - e)e = 0$, which is false. So $(1 - e) \neq R$, and $R/(1 - e)$ is not zero. In the same way $R/(e) \neq 0$, with the roles of $e$ and $1 - e$ exchanged. For the last sentence, use $(1, 0)$ in one direction and the isomorphism in the other.
:::

::: lean prop:rcrt-idempotent-split
:::

So $R$ splits as $Re \times R(1 - e)$. The set $Re$ is not a subring of $R$ in the sense of Chapter 1, since its identity $e$ is not the identity $1$ of $R$. But it is a ring in its own right.

::: example ex:rcrt-split-z6 (Splitting the integers modulo 6)
The idempotents of $\mathbb{Z}/6$ are $0$, $1$, $3$ and $4$. Take $e = 3$. Then $Re = \{0, 3\}$, with identity $3$, since $3 \cdot 3 = 9 = 3$. This ring is $\mathbb{Z}/2$. And $R(1 - e) = 4R = \{0, 2, 4\}$, with identity $4$, since $4 \cdot 2 = 2$ and $4 \cdot 4 = 4$. This ring is $\mathbb{Z}/3$. Each $r$ is $3r + 4r$, for example $5 = 3 + 2$, and this writes $\mathbb{Z}/6$ as $\mathbb{Z}/2 \times \mathbb{Z}/3$.
:::

::: check chk:rcrt-products
1. List the units and the idempotents of $\mathbb{Z} \times \mathbb{Z}/4$.
2. Find all ideals of $\mathbb{Q} \times \mathbb{Q}$. Which are maximal?
3. Find an idempotent of $\mathbb{Z}/10$ other than $0$ and $1$, and split $\mathbb{Z}/10$ with it.
:::
