---
title: Series
---

## Convergence

In $\mathbb{R}$ the terms $\frac1n$ go to 0 and the sum $\sum \frac1n$ is infinite. In a complete field with a nonarchimedean absolute value this cannot happen. T2 proved it for $\mathbb{Q}_p$ (@lem:padl-terms). The general proof is the same, and we add a statement about the order of the terms.

::: proposition prop:lcmp-series (Series with terms that go to 0)
Let $K$ be complete with a nonarchimedean absolute value, and let $a_0, a_1, a_2, \ldots \in K$.

1. The series $\sum a_n$ converges exactly when $a_n \to 0$. Then $\lvert \sum a_n \rvert \leq \max_n \lvert a_n \rvert$, with equality if exactly one term has the largest absolute value.
2. If the series converges and $n \mapsto \sigma(n)$ is a bijection of the indices, then $\sum a_{\sigma(n)}$ converges to the same sum.
:::

::: proof
1. Let $s_n = a_0 + \cdots + a_n$. If $s_n \to s$, then $a_n = s_n - s_{n - 1} \to 0$. Conversely let $a_n \to 0$ and $\varepsilon > 0$, and let $\lvert a_i \rvert \leq \varepsilon$ for all $i > N$. For $m > n \geq N$
$$ \lvert s_m - s_n \rvert = \lvert a_{n + 1} + \cdots + a_m \rvert \leq \max_{n < i \leq m} \lvert a_i \rvert \leq \varepsilon . $$ {#eq:lcmp-cauchy}
So the partial sums form a Cauchy sequence, and they converge. Let $M = \max_n \lvert a_n \rvert$, which exists since $a_n \to 0$. All partial sums satisfy $\lvert s_n \rvert \leq M$, and so does the limit. If exactly one term $a_j$ has $\lvert a_j \rvert = M$, then the sum of the other terms has an absolute value less than $M$, since their maximum is less than $M$. Then $\lvert s \rvert = M$ by @eq:padl-isosceles.

2. Let $\varepsilon$ and $N$ be as in part 1, and let $s$ be the sum. By @eq:lcmp-cauchy, $\lvert s - s_N \rvert \leq \varepsilon$. For large $n$ the indices $\sigma(0), \ldots, \sigma(n)$ contain all of $0, \ldots, N$. The other terms among them have $\lvert a_i \rvert \leq \varepsilon$. So $a_{\sigma(0)} + \cdots + a_{\sigma(n)}$ differs from $s_N$ by at most $\varepsilon$, and from $s$ by at most $\varepsilon$.
:::

::: lean prop:lcmp-series
:::

If $K$ is not complete, a series whose terms go to 0 has a sum in $\hat K$, and this sum may lie outside $K$.

::: example ex:lcmp-geometric (The geometric series)
Let $\lvert x \rvert < 1$. Then $(1 - x)(1 + x + \cdots + x^n) = 1 - x^{n + 1} \to 1$, so
$$ \sum_{n \geq 0} x^n = \frac{1}{1 - x} . $$ {#eq:lcmp-geometric}
In $\mathbb{Q}_3$ with $x = -3$ the partial sums are $1, -2, 7, -20, 61, \ldots$ and the sum is $\frac14$. @fig:lcmp-series shows them. We have $\frac14 - s_n = \frac{(-3)^{n + 1}}{4}$, so each new term moves the partial sum to a disc whose radius is 3 times smaller. In $\mathbb{R}$ many small steps can add up to a large one. Here a sum of steps of size at most $r$ stays in the disc of radius $r$.
:::

::: figure fig:lcmp-series {fig=t5-lcmp-series width=0.95}
The partial sums $s_0 = 1$, $s_1 = -2$, $s_2 = 7$, $s_3 = -20$ of $\sum (-3)^n$ in $\mathbb{Z}_3$. Each bar is a disc and is cut in its three discs of the next radius. The shaded disc in row $n$ has the center $\frac14$ and the radius $3^{-n - 1}$. All partial sums from $s_n$ on lie in it.
:::

::: example ex:lcmp-diverge (Terms that do not go to 0)
In $\mathbb{Q}_3$ the terms $\frac1n$ have $\lvert \frac1n \rvert \geq 1$, so $\sum \frac1n$ diverges there too. In $\mathbb{F}_3((t))$, the field of @sec:lcmp-laurent, the same formula has no meaning, since $3 = 0$. The series $\sum 2^n$ converges in $\mathbb{Q}_2$, with the sum $\frac{1}{1 - 2} = -1$. In $\mathbb{Q}_3$ it diverges, because $\lvert 2^n \rvert = 1$ for all $n$.
:::

## Double series and products

We often have terms $b_{ij}$ with two indices and want to add them by rows or by columns. For this it is not enough that each row and each column goes to 0.

::: lemma lem:lcmp-double-series (Double series)
Let $K$ be complete with a nonarchimedean absolute value. For $i, j \geq 0$ let $b_{ij} \in K$, and suppose that for each $\varepsilon > 0$ only finitely many pairs $(i, j)$ have $\lvert b_{ij} \rvert > \varepsilon$. Then the series $\sum_j b_{ij}$ for each $i$, the series $\sum_i b_{ij}$ for each $j$, and the series of these sums converge, and
$$ \sum_i \Bigl( \sum_j b_{ij} \Bigr) = \sum_j \Bigl( \sum_i b_{ij} \Bigr) . $$ {#eq:lcmp-double}
Both sides are the sum of all $b_{ij}$ in any order as one series.
:::

::: proof
For fixed $i$ we have $b_{ij} \to 0$ for $j \to \infty$, so $r_i = \sum_j b_{ij}$ exists. Write all pairs in one sequence. The terms go to 0 by the hypothesis, so the series has a sum $s$. It is enough to show $\sum_i r_i = s$, since the proof for the columns is the same.

Let $\varepsilon > 0$, and choose $N$ such that all pairs with $\lvert b_{ij} \rvert > \varepsilon$ have $i, j \leq N$. Let $S = \sum_{i, j \leq N} b_{ij}$, a finite sum. The rest of the series consists of terms of size at most $\varepsilon$, so $\lvert s - S \rvert \leq \varepsilon$. For $n \geq N$ the sum $r_0 + \cdots + r_n$ differs from $S$ by a sum of $n + 1$ convergent series whose terms have size at most $\varepsilon$. So $\lvert r_0 + \cdots + r_n - S \rvert \leq \varepsilon$, and $\lvert r_0 + \cdots + r_n - s \rvert \leq \varepsilon$.
:::

::: lean lem:lcmp-double-series
:::

::: pitfall pit:lcmp-rows (Rows and columns that go to 0)
Let $b_{ii} = 1$, $b_{i, i + 1} = -1$ and all other $b_{ij} = 0$. Each row and each column has at most two terms that are not 0. All row sums are 0, so their sum is 0. The first column has the sum 1 and all other columns have the sum 0, so their sum is 1. The hypothesis of @lem:lcmp-double-series fails, since infinitely many terms have the absolute value 1.
:::

::: corollary cor:lcmp-product (Product of two series)
Let $K$ be as in the lemma, and let $a_n \to 0$ and $b_n \to 0$. Then
$$ \Bigl( \sum_i a_i \Bigr) \Bigl( \sum_j b_j \Bigr) = \sum_{n \geq 0} \; \sum_{i + j = n} a_ib_j . $$ {#eq:lcmp-cauchy-product}
:::

::: proof
Let $M$ be a common bound for all $\lvert a_i \rvert$ and $\lvert b_j \rvert$. If $\lvert a_ib_j \rvert > \varepsilon$, then $\lvert a_i \rvert > \frac{\varepsilon}{M}$ and $\lvert b_j \rvert > \frac{\varepsilon}{M}$ (for $M = 0$ there is nothing to prove). This holds for finitely many pairs. By the lemma the sum by rows, which is the left side, is the sum in any order. On the right side the pairs come in the order of $i + j$.
:::

::: lean cor:lcmp-product
:::

For real series the convergence of the two factors is not enough for the last formula. Here it is enough. In @sec:lcmp-opening we used it and did not say so: the sums $c_n$ of @fig:lcmp-opening are the inner sums of @eq:lcmp-cauchy-product.

::: check chk:lcmp-series
1. Find the sum of $1 + 5 + 25 + \cdots$ in $\mathbb{Q}_5$ and its first four digits.
2. Let $a_n \to 0$ in $\mathbb{Q}_3$ with $\lvert a_0 \rvert = \lvert a_1 \rvert = 1$ and $\lvert a_n \rvert < 1$ for $n \geq 2$. Can the sum have the absolute value $\frac13$?
3. Show that $\sum_{n \geq 1} nx^{n - 1} = \frac{1}{(1 - x)^2}$ for $\lvert x \rvert < 1$ in a complete field with a nonarchimedean absolute value.
:::
