---
title: Units and idempotents of the integers modulo n
---

Let $n \geq 2$ have the prime factorization $n = p_1^{k_1} p_2^{k_2} \cdots p_r^{k_r}$, with $r$ distinct primes. The prime powers $p_i^{k_i}$ are pairwise coprime, so @cor:rcrt-f1 gives
$$ \mathbb{Z}/n \;\cong\; \mathbb{Z}/p_1^{k_1} \times \mathbb{Z}/p_2^{k_2} \times \dots \times \mathbb{Z}/p_r^{k_r} . $$ {#eq:rcrt-zn}
With the results on products of @sec:rcrt-products, each question about $\mathbb{Z}/n$ becomes a question about $\mathbb{Z}/p^k$ for a prime power. This section finds the units, the idempotents and the square roots of $1$ in this way.

## The units

By part 1 of @prop:rcrt-units-product, @eq:rcrt-zn gives an isomorphism of groups
$$ (\mathbb{Z}/n)^\times \;\cong\; (\mathbb{Z}/p_1^{k_1})^\times \times \dots \times (\mathbb{Z}/p_r^{k_r})^\times . $$ {#eq:rcrt-units-zn}
A3 proved this for two coprime factors with groups only (@cor:sdp-units-crt). Here it follows from the ring structure. An integer is coprime to $p^k$ exactly when $p$ does not divide it, so $\mathbb{Z}/p^k$ has $p^k - p^{k-1}$ units. Count both sides of @eq:rcrt-units-zn:
$$ \varphi(n) = \prod_{i=1}^{r} p_i^{k_i - 1}(p_i - 1) . $$
This is the formula of F1 for Euler's function, now with a proof by rings.

@fig:rcrt-units-grid shows the case $n = 21$. A class is a unit exactly when its remainder modulo $3$ is a unit and its remainder modulo $7$ is a unit.

::: figure fig:rcrt-units-grid {fig=a4-rcrt-units-grid width=0.9}
The classes of $\mathbb{Z}/21$ in a grid, with the rows for the remainders modulo $3$ and the columns for the remainders modulo $7$. The shaded cells are the $12$ units. They fill the block of the rows $1$, $2$ and the columns $1$ to $6$, which is $(\mathbb{Z}/3)^\times \times (\mathbb{Z}/7)^\times$.
:::

A3, Chapter 8 found the group $(\mathbb{Z}/p^k)^\times$ for each prime power (@prop:fab-units-structure). For an odd prime it is cyclic of order $p^{k-1}(p - 1)$. For $p = 2$ it is trivial for $k = 1$, cyclic of order $2$ for $k = 2$, and $\mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$ for $k \geq 3$. With @eq:rcrt-units-zn this gives the structure of every $(\mathbb{Z}/n)^\times$. For example,
$$ (\mathbb{Z}/21)^\times \cong \mathbb{Z}/2 \times \mathbb{Z}/6, \qquad (\mathbb{Z}/40)^\times \cong (\mathbb{Z}/2 \times \mathbb{Z}/2) \times \mathbb{Z}/4 . $$
@cor:fab-units-cyclic says which of these groups are cyclic.

## The idempotents

::: proposition prop:rcrt-idempotents-zn (The idempotents of the integers modulo n)
Let $n \geq 2$ have $r$ distinct prime factors. Then $\mathbb{Z}/n$ has exactly $2^r$ idempotents. Let $p^k$ be the exact power of a prime $p$ in $n$. For each set $S$ of prime factors of $n$ there is one idempotent $e$, with $e \equiv 1$ modulo $p^k$ for $p$ in $S$ and $e \equiv 0$ modulo $p^k$ for the other $p$.
:::

::: proof
First let $n = p^k$. If $e^2 \equiv e \pmod{p^k}$, then $p^k$ divides $e(e - 1)$. The integers $e$ and $e - 1$ are coprime, so $p$ divides at most one of them, and $p^k$ divides that one. So $e \equiv 0$ or $e \equiv 1$, and $\mathbb{Z}/p^k$ has only the idempotents $0$ and $1$.

For general $n$, an idempotent of the product @eq:rcrt-zn is a tuple of idempotents (@prop:rcrt-units-product). Each place is $0$ or $1$, and the places with $1$ form the set $S$. There are $2^r$ such tuples.
:::

So the number of idempotents depends only on the number of prime factors, not on their powers. For $n = 30$ there are $2^3 = 8$, the corners of @fig:rcrt-idempotents. For $n = 12 = 4 \cdot 3$ there are $4$: the numbers $0$, $1$, $4$ and $9$. Here $9 \equiv 1 \pmod 4$ and $9 \equiv 0 \pmod 3$. With @prop:rcrt-idempotent-split, each idempotent splits $\mathbb{Z}/n$ into two factors, and the idempotents $e_i$ with a single $1$ split it into the $r$ factors of @eq:rcrt-zn.

## Square roots of one

A field has only the two square roots $1$ and $-1$ of $1$, since $x^2 - 1 = (x - 1)(x + 1)$ and a field has no zero divisors. In $\mathbb{Z}/n$ there can be more. @fig:rcrt-square-roots shows the four square roots of $1$ in $\mathbb{Z}/15$.

::: figure fig:rcrt-square-roots {fig=a4-rcrt-square-roots width=0.8}
The grid of $\mathbb{Z}/15$ as in @fig:rcrt-opening. The shaded cells hold $1$, $4$, $11$ and $14$, whose squares are $1$. They lie where the rows $1$ and $2$ meet the columns $1$ and $4$, since $\pm 1$ are the square roots of $1$ modulo $3$ and modulo $5$.
:::

::: proposition prop:rcrt-square-roots (The number of square roots of one)
Let $n = 2^{k_0} p_1^{k_1} \cdots p_r^{k_r}$ with odd primes $p_1, \dots, p_r$, $r \geq 0$ and $k_0 \geq 0$. The number of $x$ in $\mathbb{Z}/n$ with $x^2 = 1$ is $2^r c$, where $c = 1$ for $k_0 \leq 1$, $c = 2$ for $k_0 = 2$, and $c = 4$ for $k_0 \geq 3$.
:::

::: proof
By @eq:rcrt-zn, $x^2 = 1$ in $\mathbb{Z}/n$ exactly when $x^2 = 1$ in each factor. So the number of square roots of $1$ is the product of the numbers for the factors.

Let $p$ be an odd prime. If $x^2 \equiv 1 \pmod{p^k}$, then $p^k$ divides $(x - 1)(x + 1)$. The two factors differ by $2$, so the odd prime $p$ divides at most one of them, and $p^k$ divides that one. So $x \equiv \pm 1$, and these are two different classes. For $p = 2$, the square roots of $1$ are the elements of order at most $2$ in $(\mathbb{Z}/2^k)^\times$. By @prop:fab-units-structure there is $1$ for $k = 1$, there are $2$ for $k = 2$, and there are $4$ for $k \geq 3$, the elements of order at most $2$ in $\mathbb{Z}/2 \times \mathbb{Z}/2^{k-2}$.
:::

For $n = 15$ the count is $2^2 = 4$, and for $n = 8$ it is $4$: the numbers $1$, $3$, $5$ and $7$. For odd $n$ the square roots of $1$ and the idempotents correspond. If $e$ is idempotent, then $u = 2e - 1$ has $u^2 = 4e^2 - 4e + 1 = 1$. Conversely, $e = (1 + u)/2$, since $2$ is a unit modulo an odd $n$.

A square root of $1$ other than $\pm 1$ splits $n$. If $u^2 \equiv 1$ and $u \not\equiv \pm 1 \pmod n$, then $n$ divides $(u - 1)(u + 1)$ but neither factor. So $\gcd(u - 1, n)$ is a factor of $n$ other than $1$ and $n$. For $n = 15$ and $u = 4$ this gives $\gcd(3, 15) = 3$. Several methods to factor large integers search for such a $u$.

::: check chk:rcrt-zn
1. Write $(\mathbb{Z}/45)^\times$ as a product of cyclic groups, and find $\varphi(45)$.
2. List the idempotents of $\mathbb{Z}/36$.
3. How many square roots of $1$ are there in $\mathbb{Z}/24$? List them.
:::
