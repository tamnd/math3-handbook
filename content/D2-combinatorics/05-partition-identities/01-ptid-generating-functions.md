---
title: Generating functions of partitions
---

A partition of $n$ is a way to write $n$ as a sum of positive integers, with the order of the terms ignored (@def:integer-partition). We draw it as a Ferrers diagram, one row of cells for each part and the largest part on top. D1 Chapter 7 found the generating function of the numbers $p(n)$ as an infinite product, and Chapter 4 sorted the same series by the number of parts. This section collects these products in one notation, and then cuts each Ferrers diagram into three pieces to get a new identity.

## Products for classes of partitions

We use $q$ as the variable, as in Chapter 4. Euler's product @eq:gf-euler-product reads
$$ \sum_{n \ge 0} p(n) \, q^n = \prod_{j \ge 1} \frac{1}{1 - q^j} . $$ {#eq:ptid-euler-product}
The factor $1/(1 - q^j) = 1 + q^j + q^{2j} + \dots$ chooses how many parts equal $j$. A partition of $n$ has no part larger than $n$, so only the factors with $j \le n$ affect the coefficient of $q^n$. This is what gives the infinite product a meaning as a formal power series, as in D1 Chapter 7.

The same reasoning gives a product for each condition on the parts that you can state part by part. If the parts must lie in a set $S$ of positive integers, keep the factors with $j \in S$. If each part may occur at most once, the factor for $j$ is $1 + q^j$. If each part may occur fewer than $k$ times, it is $1 + q^j + \dots + q^{(k-1)j}$. Each of these products has the form $\prod_j (1 - a q^j)^{\pm 1}$, and a short notation for such products saves space.

::: definition def:ptid-q-pochhammer (q-Pochhammer symbol)
Let $a$ be a variable or a monomial in $q$ and other variables. For an integer $n \ge 0$, the **q-Pochhammer symbol** is
$$ (a; q)_n = (1 - a)(1 - aq)(1 - aq^2) \cdots (1 - aq^{n-1}) , $$ {#eq:ptid-q-pochhammer}
with $(a; q)_0 = 1$. The infinite product $(a; q)_\infty = \prod_{i \ge 0} (1 - a q^i)$ is defined when each power of $q$ comes from finitely many factors. We write $(q)_n = (q; q)_n = (1 - q)(1 - q^2) \cdots (1 - q^n)$.
:::

::: lean def:ptid-q-pochhammer
:::

The notation $(q)_k$ is the one of Chapter 4, where it was the denominator of @eq:qan-box-limit. The $q$-factorial of @def:qan-q-factorial is $[n]_q! = (q)_n / (1 - q)^n$. The infinite product $(a; q)_\infty$ is defined when $a = \pm q^j$ with $j \ge 1$, and when $a = x q^j$ with $j \ge 1$ and a second variable $x$. It is not defined for $a = 1$ or $a = q^{-1}$, since then a factor is 0 or has a negative power.

The products for the main classes of partitions are now short:
$$ \sum_{n \ge 0} p(n) \, q^n = \frac{1}{(q; q)_\infty} , \qquad \prod_{j \ge 1} (1 + q^j) = (-q; q)_\infty , \qquad \prod_{j \text{ odd}} \frac{1}{1 - q^j} = \frac{1}{(q; q^2)_\infty} . $$ {#eq:ptid-three-products}
The second series counts the partitions into distinct parts, and the third counts the partitions into odd parts. A partition into parts at most $k$ has the series $1/(q)_k$, by @eq:gf-partitions-at-most.

The proof of @thm:odd-equals-distinct becomes one line. Each factor $1 + q^j$ is $(1 - q^{2j})/(1 - q^j)$, so
$$ (-q; q)_\infty = \frac{(q^2; q^2)_\infty}{(q; q)_\infty} = \frac{1}{(q; q^2)_\infty} , $$ {#eq:ptid-odd-distinct}
because the factors $1 - q^{2j}$ of the numerator cancel the factors of the denominator with an even exponent. A series with the constant term 1 has an inverse, so the division is allowed.

## Partitions with at most k parts

A partition with at most $k$ parts and a partition with parts at most $k$ are related by conjugation. Conjugation reflects the Ferrers diagram in its diagonal, so it turns rows into columns (@def:conjugate-partition).

::: proposition prop:ptid-at-most-k-parts (At most k parts)
Let $k \ge 0$. For each $n$, the number of partitions of $n$ into at most $k$ parts equals the number of partitions of $n$ with all parts at most $k$, and
$$ \sum_{\lambda \text{ has at most } k \text{ parts}} q^{|\lambda|} = \frac{1}{(q)_k} = \frac{1}{(1 - q)(1 - q^2) \cdots (1 - q^k)} . $$ {#eq:ptid-at-most-k-parts}
The partitions with exactly $k$ parts have the series $q^k / (q)_k$.
:::

::: proof
Conjugation is a bijection of the partitions of $n$ that turns the number of parts into the largest part (@thm:conjugate-partition). So the two counts agree, and the series is the one of @eq:gf-partitions-at-most with parts at most $k$. A partition with exactly $k$ parts has a first column of $k$ cells. Remove it, and a partition of $n - k$ with at most $k$ parts remains. This is a bijection, which gives the factor $q^k$.
:::

::: lean prop:ptid-at-most-k-parts
:::

Chapter 4 found the same series as the limit of a Gaussian binomial coefficient (@cor:qan-box-limit), and as a coefficient in Euler's products (@thm:qan-euler-infinite). The partitions into exactly $k$ distinct parts have the series $q^{k(k+1)/2} / (q)_k$ (@eq:qan-distinct-by-parts): remove the staircase $k, k - 1, \dots, 1$ from the parts. We use the same move with other staircases in @sec:ptid-triple-product and @sec:ptid-rogers-ramanujan.

## The Durfee square

The Ferrers diagram of a partition starts with a square of cells in its upper left corner. The largest such square cuts the diagram into three pieces, and each piece is a smaller partition.

::: definition def:ptid-durfee-square (Durfee square)
Let $\lambda = (\lambda_1, \dots, \lambda_\ell)$ be a partition. Its **Durfee square** is the largest square of $d \times d$ cells in the upper left corner of its Ferrers diagram. Its side $d$ is the largest $i$ with $\lambda_i \ge i$, and $d = 0$ for the empty partition.
:::

::: lean def:ptid-durfee-square
:::

The square of side $i$ fits in the diagram exactly when the first $i$ rows have at least $i$ cells, that is, when $\lambda_i \ge i$. If $\lambda_i \ge i$, then $\lambda_{i-1} \ge \lambda_i \ge i > i - 1$, so the values of $i$ with $\lambda_i \ge i$ form an interval $1, \dots, d$. The Durfee square of $\lambda'$ is the reflection of the Durfee square of $\lambda$, so both have the same side.

@fig:ptid-durfee shows the cut for the partition $8 + 7 + 6 + 5 + 3 + 2 + 2 + 1$ of 34. Its Durfee square has side 4, since $\lambda_4 = 5 \ge 4$ and $\lambda_5 = 3 < 5$. The cells to the right of the square form the partition $4 + 3 + 2 + 1$, and the cells below it form $3 + 2 + 2 + 1$.

::: figure fig:ptid-durfee {fig=d2-ptid-durfee width=0.9}
The partition $8 + 7 + 6 + 5 + 3 + 2 + 2 + 1$ of 34 and its Durfee square of side 4, coloured. The cells to the right of the square form $4 + 3 + 2 + 1$, with at most 4 parts. The cells below form $3 + 2 + 2 + 1$, with parts at most 4. The sizes are $16 + 10 + 8 = 34$.
:::

::: theorem thm:ptid-durfee (The Durfee square identity) {lean="none: needs the Durfee decomposition with partitions in a box"}
As formal power series in $q$,
$$ \sum_{d \ge 0} \frac{q^{d^2}}{(q)_d^2} = \frac{1}{(q; q)_\infty} . $$ {#eq:ptid-durfee}
:::

::: proof
Let $\lambda$ have the Durfee square of side $d$. The cells to the right of the square form the partition $\alpha = (\lambda_1 - d, \dots, \lambda_d - d)$, with the zero parts removed. It has at most $d$ parts. The cells below the square form $\beta = (\lambda_{d+1}, \lambda_{d+2}, \dots)$. Its parts are at most $d$, because $\lambda_{d+1} \ge d + 1$ would give a larger square. So $\lambda$ gives a triple $(d, \alpha, \beta)$ with $|\lambda| = d^2 + |\alpha| + |\beta|$.

Conversely, let $d \ge 0$, let $\alpha$ have at most $d$ parts and let $\beta$ have parts at most $d$. Put $\lambda_i = d + \alpha_i$ for $i \le d$, with $\alpha_i = 0$ when $\alpha$ has fewer parts, and $\lambda_{d+i} = \beta_i$. Since $\lambda_d \ge d \ge \beta_1$, this is a partition. Its Durfee square has side $d$, since $\lambda_d \ge d$ and $\lambda_{d+1} = \beta_1 < d + 1$. The two maps undo each other. By @prop:ptid-at-most-k-parts the triples with a given $d$ have the series $q^{d^2} \cdot \frac{1}{(q)_d} \cdot \frac{1}{(q)_d}$. Add over $d$, and use @eq:ptid-euler-product.
:::

Only the terms with $d^2 \le n$ affect the coefficient of $q^n$, so the left side of @eq:ptid-durfee is a sum of about $\sqrt{n}$ terms for each $n$. For $n = 4$ the term $d = 1$ is $q/(1 - q)^2 = q + 2q^2 + 3q^3 + 4q^4 + \dots$, and the term $d = 2$ starts with $q^4$. The coefficient of $q^4$ is $4 + 1 = 5 = p(4)$. The four partitions $4$, $3 + 1$, $2 + 1 + 1$ and $1 + 1 + 1 + 1$ have the square of side 1, and $2 + 2$ has the square of side 2.

The identity is an instance of a method that this chapter uses again. A bijection cuts each object into pieces with known generating functions, and the sum over the shape of the cut gives a new form of a known series. @sec:ptid-triple-product cuts with a rectangle instead of a square, and obtains the Jacobi triple product.

::: check chk:ptid-generating-functions
1. Find the Durfee square of $6 + 4 + 3 + 3 + 1$, and the two partitions to the right of it and below it.
2. Find the coefficient of $q^5$ on the left side of @eq:ptid-durfee, and compare it with $p(5)$.
3. Write the generating function of the partitions into parts congruent to 1 modulo 3 with a $q$-Pochhammer symbol.
:::
