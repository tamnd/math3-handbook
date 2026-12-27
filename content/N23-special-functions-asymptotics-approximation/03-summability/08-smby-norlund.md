---
title: Nörlund means and agreement
---

## Weights in reverse order

The means $(C, k)$ have the weights $A_{n-j}^{k-1}$ in @eq:smby-cesaro-partial, one fixed sequence that is read backward. This works for other sequences too.

::: definition def:smby-norlund (Nörlund mean) {lean="none: Mathlib has no summability methods for divergent series"}
Let $p_0 > 0$, $p_n \ge 0$ for $n \ge 1$, and $P_n = p_0 + \dots + p_n$. The **Nörlund mean** of $(s_n)$ with the weights $p = (p_n)$ is
$$ t_n = \frac{1}{P_n} \sum_{k=0}^{n} p_{n-k} \, s_k . $$ {#eq:smby-norlund}
:::

For $k > 0$ the weights $p_n = A_n^{k-1}$ give $P_n = A_n^k$ by @eq:smby-convolution, and the Nörlund means are the means $(C, k)$. This includes the orders $0 < k < 1$. For $-1 < k < 0$ some weights are negative, and the definition does not apply. With $p_n = 1$ we have the usual Cesàro means.

::: theorem thm:smby-norlund-regular (Regular Nörlund means) {lean="none: Mathlib has no summability methods for divergent series"}
The Nörlund method with the weights $p$ is regular if and only if $\frac{p_n}{P_n} \to 0$.
:::

::: proof
The matrix is $a_{nk} = \frac{p_{n-k}}{P_n}$ for $k \le n$. Its entries are $\ge 0$ and each row has the sum 1. So conditions 1 and 3 of @thm:smby-silverman-toeplitz always hold, and the method is regular exactly if each column tends to 0. Column 0 is $\frac{p_n}{P_n}$. So the condition is necessary. If it holds, then for each $k$ and $n \ge k$
$$ 0 \le \frac{p_{n-k}}{P_n} \le \frac{p_{n-k}}{P_{n-k}} \to 0 , $$
because $P_n \ge P_{n-k}$.
:::

For $p_n = 2^n$ we have $\frac{p_n}{P_n} \to \frac12$, and the method is not regular. It gives too much weight to $s_0$, for every $n$. For $p_n = \frac{1}{n + 1}$ it is regular, because $P_n \to \infty$.

## Two Nörlund methods agree

Suppose that one Nörlund method gives a series the sum $s$, and another one gives it the sum $s'$. Could $s$ and $s'$ be different? Neither of the two methods needs to contain the other one. The idea is to find a third method that contains both.

::: theorem thm:smby-norlund-consistent (Regular Nörlund methods agree) {lean="none: Mathlib has no summability methods for divergent series"}
Let the Nörlund methods with the weights $p$ and $q$ be regular. If they sum a sequence $(s_n)$ to $s$ and to $s'$, then $s = s'$.
:::

::: proof
Let $r_n = \sum_{j=0}^{n} p_{n-j} q_j$, and let $t_n^p$, $t_n^q$ and $t_n^r$ be the three Nörlund means. We have $r_0 = p_0 q_0 > 0$ and $r_n \ge 0$. The sum of $r_0, \dots, r_n$ is
$$ R_n = \sum_{j=0}^{n} p_{n-j} Q_j = \sum_{j=0}^{n} q_{n-j} P_j , $$
because each is the sum of $p_i q_l$ over $i + l \le n$. In the same way
$$ \sum_{k=0}^{n} r_{n-k} s_k = \sum_{j=0}^{n} p_{n-j} \sum_{k=0}^{j} q_{j-k} s_k = \sum_{j=0}^{n} p_{n-j} \, Q_j \, t_j^q . $$
Therefore
$$ t_n^r = \sum_{j=0}^{n} \gamma_{nj} \, t_j^q , \qquad \gamma_{nj} = \frac{p_{n-j} Q_j}{R_n} . $$ {#eq:smby-norlund-third}
The numbers $\gamma_{nj}$ are $\ge 0$, and their sum over $j$ is 1. For fixed $j$ we use $R_n \ge q_0 P_n \ge q_0 P_{n-j}$ and get
$$ 0 \le \gamma_{nj} \le \frac{Q_j}{q_0} \cdot \frac{p_{n-j}}{P_{n-j}} \to 0 , \qquad n \to \infty , $$
since the method of $p$ is regular. So $(\gamma_{nj})$ is a regular matrix, and $t_n^r \to s'$. If we exchange $p$ and $q$, the numbers $t_n^r$ do not change, and the same argument gives $t_n^r \to s$. So $s = s'$.
:::

We did not need to know that the method of $r$ is regular. (It is, as a product of two regular matrices, see @exr:smby-product.)

::: example ex:smby-two-values (Two regular matrices that disagree)
Let $A$ be the matrix of $t_n = s_{2n}$, and $B$ the matrix of $t_n = s_{2n+1}$. Both are regular, since a subsequence of a convergent sequence has the same limit. For the partial sums $1, 0, 1, 0, \dots$ of $1 - 1 + 1 - \cdots$, the method of $A$ gives 1 and the method of $B$ gives 0. And the Cesàro means give $\frac12$. So regularity does not make a sum unique. The answer to the question of @sec:smby-opening is: two regular methods can disagree, but two regular Nörlund methods cannot.
:::

The methods of $A$ and $B$ are not stable. Without its first term the series is $-1 + 1 - 1 + \cdots$ with the partial sums $-1, 0, -1, 0, \dots$ The method of $A$ gives it the sum $-1$, and $1 - 1 = 0$ would be right.

## A map of the methods

@fig:smby-map collects the inclusions. An arrow from one method to another means that the second one sums every series that the first one sums, with the same sum. For the methods in the picture this is proved in the chapter or in the exercises.

| Arrow | Reason |
| --- | --- |
| convergence to $(C, k)$, and $(C, k)$ to $(C, l)$, $0 < k < l$ | @thm:smby-cesaro-inclusion |
| $(C, l)$ to Abel | @thm:smby-cesaro-abel |
| convergence to $(E, q)$ | @thm:smby-silverman-toeplitz |
| $(E, q)$ to $(E, r)$, $0 < q < r$ | @exr:smby-euler-composition |
| $(E, r)$ to Borel | @exr:smby-euler-borel |

::: figure fig:smby-map {fig=n23-smby-map width=0.9}
Inclusions between the methods, with $0 < k < l$ and $0 < q < r$. Each method in a row sums all series that a method to its left sums, with the same sum. The upper row has the methods of Cesàro and Abel, the lower row those of Euler and Borel. There is no arrow between Abel and Borel.
:::

There is no arrow between the last two, in either direction. The series $\sum (-2)^n$ has the Borel sum $\frac13$, and it has no Abel sum (@ex:smby-borel-powers). The next example goes the other way.

::: example ex:smby-cesaro-not-borel (A sequence for Cesàro and not for Borel)
Let $s_n = 1$ if $4^j \le n \le 4^j + j 2^j$ for some $j \ge 1$, and $s_n = 0$ for all other $n$. Among $s_0, \dots, s_N$ with $4^J \le N < 4^{J+1}$ there are at most $\sum_{j \le J} (j 2^j + 1) \le 2J \, 2^J + J$ ones. Divided by $4^J$ this tends to 0. So the sequence is summable $(C, 1)$ to 0, and also by Abel's method.

Now look at $E(T) = e^{-T} S(T)$, the mean of the $s_n$ with Poisson weights. The Poisson distribution with the parameter $T$ has the mean $T$ and the variance $T$. By Chebyshev's inequality the weight of the $n$ with $|n - T| \ge d$ is at most $\frac{T}{d^2}$. Let $T$ be in the middle half of the block $j$, that is, at a distance of at least $\frac14 j 2^j$ from its ends. Then $1 - E(T) \le \frac{16 T}{j^2 4^j} \to 0$, since $T \le 2 \cdot 4^j$. Near $T = 2 \cdot 4^j$ the distance from all blocks is larger than $c \, 4^j$ with a constant $c > 0$, and $E(T) \to 0$. So $E(T)$ has no limit.

The integral form is $I(T) = e^{-T} \int_0^T e^t E(t) \, dt$. The weight $e^{t - T}$ is concentrated near $t = T$, and the regions above have lengths that tend to infinity. So $I(T)$ also comes near 1 and near 0 again and again, and the series is not Borel summable.
:::

::: check chk:smby-norlund
1. Let $p_0 = p_1 = 1$ and $p_n = 0$ for $n \ge 2$. Which means are these, and which sum do they give to $1 - 1 + 1 - 1 + \cdots$? Compare with $(C, 1)$.
2. Is the Nörlund method with $p_n = n!$ regular?
3. For $p_n = q_n = 1$ find $r_n$ and $R_n$, and say which method belongs to $r$.
:::
