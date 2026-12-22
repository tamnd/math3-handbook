---
title: The q-binomial theorem
---

The binomial theorem expands $(1 + x)^n$, a product of $n$ equal factors. Its $q$-analogue changes the factors: the $i$-th factor is $1 + q^i x$. This section expands the new product in two ways, and lets the number of factors grow to infinity.

## Cauchy's product

Expand $(1 + x)(1 + qx)$ and $(1 + x)(1 + qx)(1 + q^2 x)$:
$$ 1 + (1 + q) x + q x^2 , \qquad 1 + (1 + q + q^2) x + (q + q^2 + q^3) x^2 + q^3 x^3 . $$
The coefficient $q + q^2 + q^3$ is $q \binom{3}{2}_q$, and $q^3 = q^3 \binom{3}{3}_q$. The pattern holds for all $n$.

::: theorem thm:qan-q-binomial-theorem (The q-binomial theorem)
For each $n \ge 0$,
$$ \prod_{i=0}^{n-1} (1 + q^i x) = \sum_{k=0}^{n} q^{\binom{k}{2}} \binom{n}{k}_q x^k . $$ {#eq:qan-q-binomial}
:::

::: lean thm:qan-q-binomial-theorem
:::

This identity is the **q-binomial theorem**. At $q = 1$ it is the binomial theorem $(1 + x)^n = \sum_k \binom{n}{k} x^k$ (@prop:bin-expansion). We give two proofs: one by induction, which uses a $q$-Pascal rule, and one that counts partitions.

::: proof
The first proof is by induction on $n$. For $n = 0$ both sides are 1. Let $n \ge 1$, and write $P_n(x)$ for the left side of @eq:qan-q-binomial. Then $P_n(x) = P_{n-1}(x) \, (1 + q^{n-1} x)$, so the coefficient of $x^k$ in $P_n(x)$ is the coefficient of $x^k$ in $P_{n-1}(x)$ plus $q^{n-1}$ times the coefficient of $x^{k-1}$. By the induction hypothesis this is
$$ q^{\binom{k}{2}} \binom{n-1}{k}_q + q^{n-1} q^{\binom{k-1}{2}} \binom{n-1}{k-1}_q = q^{\binom{k}{2}} \Bigl( \binom{n-1}{k}_q + q^{n-k} \binom{n-1}{k-1}_q \Bigr) , $$
since $\binom{k}{2} - \binom{k-1}{2} = k - 1$. The bracket is $\binom{n}{k}_q$ by the second $q$-Pascal rule @eq:qan-pascal-2.
:::

::: proof
The second proof counts. To expand the product, choose from each factor $1 + q^i x$ either the term 1 or the term $q^i x$. Let $S \subseteq \{0, 1, \dots, n - 1\}$ be the set of the $i$ where you choose $q^i x$. The choice gives the term $q^{\sum S} x^{|S|}$, where $\sum S$ is the sum of the elements of $S$. So the coefficient of $x^k$ is
$$ \sum_{S} q^{\sum S} , $$
over the sets $S = \{s_1 < s_2 < \dots < s_k\}$ of $k$ distinct numbers from $0$ to $n - 1$. Put $\mu_i = s_i - (i - 1)$. Since $s_{i+1} \ge s_i + 1$, the numbers satisfy $0 \le \mu_1 \le \mu_2 \le \dots \le \mu_k \le n - k$. Read backwards, they form a partition that fits in the box $k \times (n - k)$, and each such partition comes from exactly one $S$, by $s_i = \mu_i + i - 1$. The sum of the $s_i$ is $|\mu| + (0 + 1 + \dots + (k - 1)) = |\mu| + \binom{k}{2}$. So the coefficient of $x^k$ is $q^{\binom{k}{2}}$ times the sum of $q^{|\mu|}$ over the partitions in the box, which is $\binom{n}{k}_q$ by @thm:qan-partitions-in-box.
:::

The second proof is a statement about partitions into distinct parts. A set $S$ of $k$ distinct numbers is a partition into $k$ distinct parts, where one part may be 0. Removing the staircase $0, 1, \dots, k - 1$ from it leaves a partition with at most $k$ parts. You met the same staircase in the proof that the number of partitions into distinct parts has the product @eq:gf-distinct-product.

The product @eq:qan-q-binomial has a second finite form, for the inverses of the factors.

::: proposition prop:qan-negative-q-binomial (The inverse product) {lean="none: infinite power series identity in two variables, long"}
For each $n \ge 1$, as formal power series in $x$ with polynomial coefficients in $q$,
$$ \prod_{i=0}^{n-1} \frac{1}{1 - q^i x} = \sum_{k \ge 0} \binom{n + k - 1}{k}_q x^k . $$ {#eq:qan-inverse-product}
:::

::: proof
Expand each factor as $\sum_{m \ge 0} q^{im} x^m$. A term of the product chooses a number $m_i \ge 0$ for each $i$ from $0$ to $n - 1$, and gives $q^{\sum_i i m_i} x^{\sum_i m_i}$. Read the choice as the multiset with $m_i$ copies of $i$: a sequence $0 \le s_1 \le \dots \le s_k \le n - 1$ with $k = \sum_i m_i$ and $\sum_j s_j = \sum_i i m_i$. Read backwards, it is a partition that fits in the box $k \times (n - 1)$. So the coefficient of $x^k$ is $\binom{k + n - 1}{k}_q$ by @thm:qan-partitions-in-box.
:::

At $q = 1$ this is the series $(1 - x)^{-n} = \sum_k \binom{n + k - 1}{k} x^k$ of D1 Chapter 7, which counts multisets.

## Euler's infinite products

Let $n$ grow in @eq:qan-q-binomial and @eq:qan-inverse-product. We work with formal power series in $x$ whose coefficients are formal power series in $q$, and the limit is taken coefficient by coefficient, as in D1 Chapter 7. Write
$$ (q)_k = (1 - q)(1 - q^2) \cdots (1 - q^k) , $$
with $(q)_0 = 1$, for the denominator of @eq:qan-box-limit.

::: theorem thm:qan-euler-infinite (Euler's two products) {lean="none: infinite products in two variables, long"}
As formal power series in $x$ and $q$,
$$ \prod_{i \ge 0} (1 + q^i x) = \sum_{k \ge 0} \frac{q^{\binom{k}{2}}}{(q)_k} \, x^k , $$ {#eq:qan-euler-distinct}
$$ \prod_{i \ge 0} \frac{1}{1 - q^i x} = \sum_{k \ge 0} \frac{1}{(q)_k} \, x^k . $$ {#eq:qan-euler-all}
:::

::: proof
Fix $k$ and $m$. In the product of the factors $1 + q^i x$ for $i < n$, the coefficient of $x^k q^m$ counts the sets $S$ of $k$ numbers below $n$ with the sum $m$. A set with the sum $m$ has all its elements at most $m$, so this count does not change once $n > m$. Hence the infinite product in @eq:qan-euler-distinct is defined, and its coefficient of $x^k$ is the limit of the coefficient $q^{\binom{k}{2}} \binom{n}{k}_q$ of @eq:qan-q-binomial. By @eq:qan-box-limit with $a = k$ and $b = n - k$, this limit is $q^{\binom{k}{2}}/(q)_k$.

For @eq:qan-euler-all, the coefficient of $x^k q^m$ in the finite product counts the multisets of $k$ numbers below $n$ with the sum $m$, and again it does not change once $n > m$. The coefficient of $x^k$ in @eq:qan-inverse-product is $\binom{n + k - 1}{k}_q$, and @eq:qan-box-limit with $a = k$ and $b = n - 1$ gives the limit $1/(q)_k$.
:::

Both proofs read the right side as partitions. In @eq:qan-euler-all, the coefficient of $x^k q^m$ is the number of partitions of $m$ into at most $k$ parts, where the parts are the nonzero elements of a multiset of $k$ numbers. In @eq:qan-euler-distinct, it is the number of sets of $k$ distinct numbers $\ge 0$ with the sum $m$.

Euler's products contain the generating functions of D1 Chapter 7 as special cases. Put $x = q$ in @eq:qan-euler-distinct. The left side becomes $\prod_{i \ge 1} (1 + q^i)$, the generating function @eq:gf-distinct-product of the partitions into distinct parts, and $\binom{k}{2} + k = \binom{k+1}{2}$, so
$$ \prod_{i \ge 1} (1 + q^i) = \sum_{k \ge 0} \frac{q^{\binom{k+1}{2}}}{(1 - q)(1 - q^2) \cdots (1 - q^k)} . $$ {#eq:qan-distinct-by-parts}
The term $k$ counts the partitions into exactly $k$ distinct parts: remove the staircase $k, k - 1, \dots, 1$, with $\binom{k+1}{2}$ cells, and a partition with at most $k$ parts remains. In the same way $x = q$ in @eq:qan-euler-all gives
$$ \prod_{i \ge 1} \frac{1}{1 - q^i} = \sum_{k \ge 0} \frac{q^k}{(1 - q)(1 - q^2) \cdots (1 - q^k)} , $$ {#eq:qan-all-by-parts}
Euler's product @eq:gf-euler-product sorted by the number of parts. The two substitutions are allowed because the term $x^k$ becomes $q^k$, and only finitely many terms contribute to each power of $q$. Chapter 5 continues with identities of this kind, and with Euler's pentagonal number theorem.

::: check chk:qan-binomial-theorem
1. Expand $(1 + x)(1 + qx)(1 + q^2 x)(1 + q^3 x)$ and compare the coefficients with @eq:qan-q-binomial.
2. Which sets $S$ give the terms of $q^4 x^2$ in the product of question 1?
3. Find the coefficient of $x^2 q^3$ on both sides of @eq:qan-euler-all.
:::
