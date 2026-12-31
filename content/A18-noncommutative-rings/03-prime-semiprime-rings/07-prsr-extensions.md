---
title: Matrices and polynomials
---

The prime radical passes to matrix rings and to polynomial rings entry by entry. So does the property of being prime.

::: proposition prop:prsr-matrices (Matrix rings) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a ring and $n \geq 1$. The primes of $M_n(R)$ are the ideals $M_n(P)$ for the primes $P$ of $R$, and
$$ \operatorname{Nil}_*(M_n(R)) = M_n(\operatorname{Nil}_*(R)) . $$
In particular $M_n(R)$ is semiprime exactly when $R$ is semiprime.
:::

::: proof
By A6, @prop:artw-matrix-ideals, every ideal of $M_n(R)$ is $M_n(I)$ for exactly one ideal $I$ of $R$. Reduction of each entry modulo $I$ is a ring map from $M_n(R)$ onto $M_n(R/I)$ with kernel $M_n(I)$, so
$$ M_n(R) / M_n(I) \cong M_n(R/I) . $$
By @prop:prsr-elements, $M_n(I)$ is prime exactly when $M_n(R/I)$ is a prime ring. By @prop:prsr-first-examples, part 3, this holds exactly when $R/I$ is a prime ring, that is, when $I$ is prime.

A matrix lies in every $M_n(P)$ exactly when each entry lies in every $P$. So the intersection of the primes of $M_n(R)$ is $M_n(\operatorname{Nil}_*(R))$. This also holds for $R = 0$, where both rings have no primes. The last claim follows by @prop:prsr-semiprime, since $M_n(I) = 0$ exactly when $I = 0$.
:::

@fig:prsr-matrices shows the case $R = \mathbb{Z}/12$ and $n = 2$.

::: figure fig:prsr-matrices {fig=a18-prsr-matrices width=0.9}
The ideals of $\mathbb{Z}/12$ and of $M_2(\mathbb{Z}/12)$, where $(d)$ stands for $d\mathbb{Z}/12$. The map $I \mapsto M_2(I)$ keeps inclusions, and it sends the two primes $2\mathbb{Z}/12$ and $3\mathbb{Z}/12$ to the two primes of $M_2(\mathbb{Z}/12)$. Their intersections $6\mathbb{Z}/12$ and $M_2(6\mathbb{Z}/12)$ are the two prime radicals, and a circle marks them.
:::

For example, $\operatorname{Nil}_*(\mathbb{Z}/4) = 2\mathbb{Z}/4$, so $\operatorname{Nil}_*(M_2(\mathbb{Z}/4)) = M_2(2\mathbb{Z}/4)$. This ideal has square $0$, since $(2a)(2b) = 4ab = 0$ in $\mathbb{Z}/4$. The nilpotent element $E_{12}$ does not lie in it.

Let $R[t]$ be the ring of polynomials $\sum_i a_i t^i$ with coefficients $a_i$ in $R$, where $t$ commutes with every element of $R$. For an ideal $I$ of $R$, let $I[t]$ be the set of polynomials with all coefficients in $I$.

::: proposition prop:prsr-polynomials (Polynomial rings) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Let $R$ be a ring.

1. If $R$ is prime, then $R[t]$ is prime.
2. $\operatorname{Nil}_*(R[t]) = \operatorname{Nil}_*(R)[t]$. In particular $R[t]$ is semiprime exactly when $R$ is semiprime.
:::

::: proof
1. Since $R \neq 0$, we have $R[t] \neq 0$. Let $f, g \in R[t]$ be nonzero, with leading terms $a t^d$ and $b t^e$. Pick $r \in R$ with $a r b \neq 0$. Since $t$ commutes with $r$, the polynomial $f r g$ has the coefficient $a r b$ at $t^{d+e}$. So $f \, R[t] \, g \neq 0$, and $R[t]$ is prime by @prop:prsr-elements.

2. Let $N = \operatorname{Nil}_*(R)$. First let $P$ be a prime of $R$. Reduction of each coefficient modulo $P$ is a ring map from $R[t]$ onto $(R/P)[t]$ with kernel $P[t]$. The ring $(R/P)[t]$ is prime by part 1, so $P[t]$ is a prime of $R[t]$. The intersection of the $P[t]$ is $N[t]$. Thus $\operatorname{Nil}_*(R[t]) \subseteq N[t]$.

Now let $Q$ be a prime of $R[t]$, and let $P = Q \cap R$. Then $P$ is an ideal of $R$, and $P \neq R$, since $1 \notin Q$. Let $a, b \in R$ with $a R b \subseteq P$. For every $f = \sum f_i t^i$ in $R[t]$, the polynomial $a f b = \sum (a f_i b) t^i$ lies in $Q$. So $a R[t] b \subseteq Q$, and $a \in Q$ or $b \in Q$, that is, $a \in P$ or $b \in P$. So $P$ is prime, and $N \subseteq P \subseteq Q$. Since $Q$ is an ideal of $R[t]$ that contains $N$, it contains each $c \, t^i$ with $c \in N$, and so it contains $N[t]$. Thus $N[t] \subseteq \operatorname{Nil}_*(R[t])$.

The last claim follows by @prop:prsr-semiprime, since $N[t] = 0$ exactly when $N = 0$.
:::

For the triangular ring $T$ over $\mathbb{Z}$ we get $\operatorname{Nil}_*(T[t]) = N[t]$. With part 1 and @prop:prsr-matrices, the rings $M_n(R[t])$ and $M_n(R)[t]$ are prime whenever $R$ is prime.

::: check chk:prsr-extensions

1. Find $\operatorname{Nil}_*(M_2(\mathbb{Z}/8))$.
2. Is $M_2(\mathbb{Z}[t])$ a prime ring?
3. Give a nonzero element of degree $1$ in $\operatorname{Nil}_*((\mathbb{Z}/4)[t])$.
:::
