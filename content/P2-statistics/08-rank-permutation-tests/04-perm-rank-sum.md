---
title: The rank-sum test
---

Two samples now: $X_1, \dots, X_m$ from a continuous law $F$ and $Y_1, \dots, Y_n$ from a continuous law $G$, all independent. The hypothesis is $H_0 : F = G$. Under it the $N = m + n$ values form one i.i.d. sample, and by @thm:perm-ranks-uniform every split of the ranks $1, \dots, N$ into the two groups is equally likely.

## Two forms of one statistic

::: definition def:perm-rank-sum (Rank-sum statistic)
Rank the $N$ values of the pooled sample. The rank-sum statistic $W$ is the sum of the ranks of $Y_1, \dots, Y_n$. The Mann-Whitney statistic is the number of pairs in which the $Y$ is larger,
$$ U = \#\{(i, j) : X_i < Y_j\} . $$
The **rank-sum test**, or Wilcoxon-Mann-Whitney test, rejects $H_0$ when $W$ is far from its mean $\frac{n(N+1)}{2}$.
:::

::: lean def:perm-rank-sum
:::

@fig:perm-rank-sum shows the ranks of two samples on one line, and @fig:perm-u-grid shows the pairs that $U$ counts.

::: proposition prop:perm-u-pairs (Rank sum and pairs)
With no ties, $W = U + \frac{n(n+1)}{2}$.
:::

::: proof
Let $Y_{(j)}$ be the $j$-th smallest of the $Y$ values. Below it in the pooled sample lie $j - 1$ values of $Y$ and the $X_i$ with $X_i < Y_{(j)}$, so its rank is $j + \#\{i : X_i < Y_{(j)}\}$. Summing over $j$ gives $W = \frac{n(n+1)}{2} + U$.
:::

::: lean prop:perm-u-pairs
:::

The two forms answer different needs. The rank sum is quick to compute by hand. The count $U$ has a meaning: $\frac{U}{mn}$ is the share of pairs with $X < Y$, and since $E \, 1\{X_i < Y_j\} = P(X < Y)$, it is an [[unbiased-estimator|unbiased estimator]] of $P(X < Y)$. Under $H_0$ this probability is $\frac12$.

::: figure fig:perm-rank-sum {fig=p2-perm-rank-sum width=0.82}
The bus waits of Lan (12 values, hollow) and Minh (15 values, filled) on one line, in units of 10 minutes, with their ranks in the pooled sample. Minh's values hold most of the high ranks.
:::

::: proposition prop:perm-rank-sum-moments (Mean and variance of the rank sum)
Under $H_0$, $E W = \frac{n(N+1)}{2}$ and $\operatorname{Var} W = \frac{mn(N+1)}{12}$.
:::

::: proof
By @thm:perm-ranks-uniform each rank $R_i$ is uniform on $\{1, \dots, N\}$, with mean $\frac{N+1}{2}$ and variance $\frac{N^2-1}{12}$. All pairs $R_i, R_j$ with $i \ne j$ have the same covariance $c$. The sum of all $N$ ranks is the constant $\frac{N(N+1)}{2}$, so
$$ 0 = \operatorname{Var} \sum_{i=1}^N R_i = N \frac{N^2 - 1}{12} + N(N-1) c , $$
and $c = -\frac{N+1}{12}$. Now $W$ is a sum of $n$ ranks, so $E W = \frac{n(N+1)}{2}$ and
$$ \operatorname{Var} W = n \frac{N^2-1}{12} - n(n-1) \frac{N+1}{12} = \frac{n(N+1)}{12} \bigl((N - 1) - (n - 1)\bigr) = \frac{mn(N+1)}{12} . $$
:::

::: lean prop:perm-rank-sum-moments
:::

## The exact null law

The law of $U$ under $H_0$ is a count. Of the $\binom{N}{n}$ equally likely orders of the $m$ letters $x$ and the $n$ letters $y$, how many have exactly $u$ pairs with an $x$ before a $y$? Look at the largest value. If it is a $y$, it stands after all $m$ values of $x$ and adds $m$ pairs. If it is an $x$, it adds none.

::: algorithm alg:perm-rank-sum-null (The exact null law of $U$)
1. Let $c(i, j, u)$ be the number of orders of $i$ letters $x$ and $j$ letters $y$ with $u$ pairs $x$ before $y$. Set $c(i, 0, 0) = c(0, j, 0) = 1$.
2. For $i = 1, \dots, m$ and $j = 1, \dots, n$, set $c(i, j, u) = c(i, j-1, u-i) + c(i-1, j, u)$, a term being 0 when its $u$ is out of range.
3. Return $P(U = u) = c(m, n, u) / \binom{N}{n}$ for $u = 0, \dots, mn$.
:::

```go file=examples/P2/rank/rank.go region=rank-sum-null
// c[i][j][u] counts the orders of i x's and j y's with u pairs x < y.
// The largest value is a y, which beats all i x's, or an x, which beats none.
c := make([][][]float64, m+1)
for i := range c {
    c[i] = make([][]float64, n+1)
    for j := range c[i] {
        c[i][j] = make([]float64, i*j+1)
        if i == 0 || j == 0 {
            c[i][j][0] = 1
            continue
        }
        for u := range c[i][j] {
            if u >= i {
                c[i][j][u] += c[i][j-1][u-i]
            }
            if u < len(c[i-1][j]) {
                c[i][j][u] += c[i-1][j][u]
            }
        }
    }
}
total := 0.0
for _, v := range c[m][n] {
    total += v
}
p := c[m][n]
for u := range p {
    p[u] /= total
}
return p
```

Mann and Whitney gave this recursion and tables of the law for samples up to 8 [@mann1947].

::: example ex:perm-bus-rank-sum (The bus waits)
Chapter 9 compared the bus waits of Lan, $m = 12$ values, and Minh, $n = 15$ values (@ex:boot-two-sample). There are no ties among the 27 values. Minh's ranks add to $W = 252$, and $U = 132$ of the 180 pairs have Lan's wait shorter, so $\frac{U}{mn} = 0.733$ estimates $P(X < Y)$. Under $H_0$, $E W = 210$ and $\operatorname{Var} W = \frac{12 \cdot 15 \cdot 28}{12} = 420$, a standard deviation of 20.49. The exact law of @alg:perm-rank-sum-null gives the two-sided p-value $2 P(U \ge 132) = 0.041$. The normal approximation with the continuity correction gives $z = \frac{251.5 - 210}{20.49} = 2.03$ and the p-value 0.043.
:::

The rank-sum test uses only the order of the values, so Minh's long wait of 6.39 counts as the highest rank and no more. The tests of Chapter 9 on these data, based on means, gave the p-values 0.051 and 0.088.

::: figure fig:perm-u-grid {fig=p2-perm-u-grid width=0.68}
The $12 \times 15$ grid of pairs $(x_i, y_j)$ for the bus waits, with both samples sorted. A cell is shaded when $x_i < y_j$; 132 of the 180 cells are shaded. Under $H_0$ about half would be.
:::

## Ties

Rounded data have ties. Give tied values their midranks (@def:perm-rank) and count a tie as one half in $U$. Under $H_0$ the pooled values are still exchangeable, so every split of the given midranks into the two groups is equally likely. The exact test then counts splits of the midranks, which a program does directly, and its level stays exact. Only the formula for the variance changes: each group of $t$ tied values lowers $\operatorname{Var} W$ by $\frac{mn(t^3 - t)}{12 N(N-1)}$.

::: pitfall pit:perm-rank-sum-shape (The rank-sum test is not a test of medians)
The rank-sum test detects $P(X < Y) \ne \frac12$. When $F$ and $G$ differ only by a shift, this is a difference of medians. When their shapes differ, two laws with the same median can have $P(X < Y)$ far from $\frac12$, and two laws with different medians can have $P(X < Y) = \frac12$. Say which question the test answers before reading its p-value as a statement about medians.
:::

::: check chk:perm-rank-sum
1. Samples $x = (3.1, 5.4)$ and $y = (2.0, 4.2, 6.6)$. Find $W$ and $U$, and check @prop:perm-u-pairs.
2. For $m = n = 10$, find the mean and the standard deviation of $W$ under $H_0$.
3. How many orders of 2 letters $x$ and 2 letters $y$ have $U = 2$?
:::
