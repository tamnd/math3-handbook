---
title: Goldie rank and minimal primes
---

The ring of fractions $Q(R)$ is a product of matrix rings over division rings. Its length is the uniform dimension of $R$, and its factors match the minimal primes of $R$.

## Goldie rank

::: proposition prop:gold-rank (Goldie rank) {lean="none: Mathlib has no uniform dimension"}
Let $R \neq 0$ be a semiprime left Goldie ring, and let $Q = Q(R)$.

1. $\operatorname{u.dim} R = \operatorname{u.dim} Q$, and this number is the length of $Q$ as a left $Q$-module.
2. If $R$ is prime, then $Q \cong M_n(D)$ for a division ring $D$, with $n = \operatorname{u.dim} R$.
:::

::: proof
1. Step 3 of the proof of @thm:gold-goldie turns a direct sum of $k$ nonzero left ideals $L_i$ of $R$ into the direct sum of the $Q L_i$ in $Q$. Conversely, let $J_1 \oplus \cdots \oplus J_k$ be a direct sum of nonzero left ideals of $Q$. The $J_i \cap R$ are nonzero by fact 2 of that proof, and their sum is direct. So $R$ and $Q$ have direct sums with the same numbers of terms. By parts 2 and 3 of @thm:gold-uniform-dimension, the uniform dimension is the largest such number, so $\operatorname{u.dim} R = \operatorname{u.dim} Q$. Write $Q = L'_1 \oplus \cdots \oplus L'_n$ with simple left ideals, by A6, @cor:ssm-ring-finite. A simple module is uniform, so $\operatorname{u.dim} Q = n$, and $n$ is the length of $Q$.
2. By @thm:gold-goldie[2], $Q$ is simple, and it is left Artinian since it has finite length. By A6, @thm:artw-wedderburn, $Q \cong M_m(D)$ for a division ring $D$. The ring $M_m(D)$ is the direct sum of its $m$ columns, which are simple left modules, so its length is $m$. By part 1, $m = \operatorname{u.dim} R$.
:::

For a semiprime left Goldie ring $R$ we call $\operatorname{u.dim} R$ the **Goldie rank** of $R$. The rank of $M_2(\mathbb{Z})$ is $2$, and $Q(M_2(\mathbb{Z})) = M_2(\mathbb{Q})$. A left Noetherian domain has rank $1$, since its ring of fractions is a division ring (@prop:oreq-noetherian-domain). The rank of $\mathbb{Z}[C_2]$ is $2$, the length of $\mathbb{Q} \times \mathbb{Q}$.

## Minimal primes

::: proposition prop:gold-minimal-primes (Fractions and minimal primes) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R \neq 0$ be a semiprime left Goldie ring. Write $Q(R) = Q_1 \times \cdots \times Q_r$ with simple rings $Q_i$, and let $\pi_i$ be the projection onto $Q_i$. Put $P_i = \{ a \in R : \pi_i(a) = 0 \}$.

1. $P_1, \ldots, P_r$ are distinct, they are exactly the minimal primes of $R$, and $P_1 \cap \cdots \cap P_r = 0$.
2. Each $R/P_i$ is prime and left Goldie, and $\pi_i$ gives $Q(R/P_i) \cong Q_i$. So $Q(R) \cong Q(R/P_1) \times \cdots \times Q(R/P_r)$.

In particular this holds for every semiprime left Noetherian ring, by @prop:gold-goldie-rings[3].
:::

The decomposition of $Q(R)$ exists by A6, @thm:artw-artin-wedderburn, since $Q(R)$ is semisimple by @thm:gold-goldie[1]. The hypotheses on $R$ enter only here. The rest of the proof works inside $Q(R)$, and $R \neq 0$ gives $r \geq 1$. @fig:gold-primes draws the case $R = \mathbb{Z}[C_2]$.

::: proof
Let $e_i = \pi_i(1)$, seen as an element of $Q(R)$. The $e_i$ are central, $e_i e_j = 0$ for $i \neq j$, and $e_1 + \cdots + e_r = 1$. Put $R_i = \pi_i(R) \cong R/P_i$, and let $C_i$ be the set of the regular elements of $R_i$.

2. First, each $d \in C_i$ is a unit of $Q_i$. Let $qd = 0$ with $q \in Q_i$. Write $q = \pi_i(c)^{-1} \pi_i(b)$ with $c$ regular in $R$. Then $\pi_i(b) d = 0$ in $R_i$, so $\pi_i(b) = 0$ and $q = 0$. So $x \mapsto xd$ is an injective map of left $Q_i$-modules from $Q_i$ to $Q_i$. The ring $Q_i$ is semisimple by A6, @thm:artw-artin-wedderburn, so it has finite length by A6, @cor:ssm-ring-finite. Hence the image $Q_i d$ is all of $Q_i$, by A6, @thm:flen-length-additive. Thus $yd = 1$ for some $y$. Then $(dy - 1) d = 0$, so $dy = 1$.

Next, every element of $Q_i$ is $\pi_i(c^{-1} a) = \pi_i(c)^{-1} \pi_i(a)$ with $c$ regular in $R$, and $\pi_i(c)$ is a unit, so it lies in $C_i$. The inclusion $R_i \to Q_i$ has kernel $0$. By @def:oreq-left-fractions and @thm:oreq-localization, $Q_i$ is the ring of left fractions of $R_i$ with respect to $C_i$. The ring $Q_i$ is simple and semisimple, and $R_i \neq 0$ since $e_i \neq 0$. By both parts of @thm:gold-goldie, $R_i$ is prime and left Goldie, and $Q(R_i) = Q_i$.

1. By part 2, each $P_i$ is a prime ideal. An element of $P_1 \cap \cdots \cap P_r$ has all its components $0$, so it is $0$. Let $P$ be a prime ideal. The product $P_1 P_2 \cdots P_r$ lies in $P_1 \cap \cdots \cap P_r = 0 \subseteq P$, so $P$ contains some $P_i$, by @prop:prsr-elements[3]. Now let $i \neq j$. The left ideal $Q(R) e_i$ is not $0$, so by fact 2 in the proof of @thm:gold-goldie it contains some $a \in R$ with $a \neq 0$. Then $\pi_j(a) = 0$ and $\pi_i(a) \neq 0$. So $a \in P_j$ and $a \notin P_i$, and $P_j \not\subseteq P_i$.

So every prime contains some $P_i$, and no $P_j$ lies in another $P_i$. If a prime $P$ lies in $P_i$, then $P_j \subseteq P \subseteq P_i$ for some $j$, so $j = i$ and $P = P_i$. Thus each $P_i$ is a minimal prime. A minimal prime $P$ contains some $P_i$, so $P = P_i$.
:::

::: example ex:gold-primes-c2 (The minimal primes of the group ring of order 2)
For $R = \mathbb{Z}[C_2]$ and $\pi$ as in @ex:gold-group-ring, $P_1 = \mathbb{Z}(1 - g)$ and $P_2 = \mathbb{Z}(1 + g)$. Both quotients are $\mathbb{Z}$, with ring of fractions $\mathbb{Q}$, and the map $R \to R/P_1 \times R/P_2$ is $a + bg \mapsto (a + b, a - b)$. Its image has index $2$ in $\mathbb{Z} \times \mathbb{Z}$, so $R$ is not the product of its prime quotients, but $Q(R) = \mathbb{Q} \times \mathbb{Q}$ is the product of their fractions. The program of the chapter checks this map, its image and its fractions on random elements.
:::

::: figure fig:gold-primes {fig=a18-gold-primes width=0.6}
The ring $\mathbb{Z}[C_2]$ inside $R/P_1 \times R/P_2 = \mathbb{Z} \times \mathbb{Z}$. Its image is the set of the filled points, the pairs with the same parity. The point $(2, 0)$ is the image of the zero divisor $1 + g$, and $(3, -1)$ is that of the regular element $1 + 2g$.
:::

::: check chk:gold-rank

1. Find the Goldie rank of $M_3(\mathbb{Z})$ and of $\mathbb{Z} \times \mathbb{Z}$.
2. Find the minimal primes of $\mathbb{Z} \times \mathbb{Z}$, and check @prop:gold-minimal-primes for it.
3. In the proof of part 2, where does the finite length of $Q_i$ enter?
:::
