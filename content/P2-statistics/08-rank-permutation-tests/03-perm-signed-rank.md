---
title: The Wilcoxon signed-rank test
---

The sign test throws away the sizes of the values. When the law is symmetric, the ranks of the sizes carry information too, and a test can use them with the same exact control of its level. This section computes the null law of that test with a [[probability-generating-function|generating function]] and derives an estimator from it.

## The statistic and its null law

Let $X_1, \dots, X_n$ be an i.i.d. sample from a continuous law that is symmetric about $\theta$, and test $H_0 : \theta = 0$. Rank the sizes $|X_1|, \dots, |X_n|$, and let $R_i^+$ be the rank of $|X_i|$.

::: definition def:perm-signed-rank (Signed-rank statistic)
The signed-rank statistic is the sum of the ranks of the sizes of the positive values,
$$ W^+ = \sum_{i : X_i > 0} R_i^+ . $$
The **Wilcoxon signed-rank test** of $H_0 : \theta = 0$ rejects when $W^+$ is far from $\frac{n(n+1)}{4}$.
:::

::: lean def:perm-signed-rank
:::

::: theorem thm:perm-signed-rank-null (The null law of the signed-rank statistic)
Under $H_0$, $W^+$ has the law of $\sum_{k=1}^n k B_k$, where $B_1, \dots, B_n$ are independent Bernoulli variables with the parameter $\frac12$. Its probability generating function is
$$ E z^{W^+} = 2^{-n} \prod_{k=1}^n (1 + z^k) , $$
and its law is symmetric about $\frac{n(n+1)}{4}$.
:::

::: proof
Let $X$ have a continuous law that is symmetric about 0, and $t \ge 0$. Symmetry gives $P(0 < X \le t) = P(-t \le X < 0)$, and $P(X = 0) = 0$, so $P(X > 0, |X| \le t) = \frac12 P(|X| \le t)$. Thus the sign of $X$ is independent of $|X|$ and is positive with probability $\frac12$. For the sample, the signs are then independent fair coins, independent of the vector of sizes.

Let $D_k$ be the index of the value whose size has rank $k$, and $B_k = 1$ when $X_{D_k} > 0$. The indices $D_k$ depend only on the sizes, so given the sizes, $B_1, \dots, B_n$ are independent fair coins. Their law does not depend on the sizes, so they are independent fair coins without the condition too. Now $W^+ = \sum_k k B_k$. The generating function of $k B_k$ is $\frac{1 + z^k}{2}$, and the generating function of a sum of independent terms is the product (@thm:pgf-sum-independent). Replacing each $B_k$ with $1 - B_k$ keeps the law and maps $W^+$ to $\frac{n(n+1)}{2} - W^+$, which gives the symmetry.
:::

::: lean thm:perm-signed-rank-null
:::

The law is free of the symmetric law of the data. Expanding the product gives it: the coefficient of $z^w$ counts the subsets of $\{1, \dots, n\}$ with sum $w$. For $n = 3$, $(1 + z)(1 + z^2)(1 + z^3) = 1 + z + z^2 + 2z^3 + z^4 + z^5 + z^6$, so $P(W^+ = 3) = \frac{2}{8}$.

::: proposition prop:perm-signed-rank-moments (Mean and variance)
Under $H_0$, $E W^+ = \frac{n(n+1)}{4}$ and $\operatorname{Var} W^+ = \frac{n(n+1)(2n+1)}{24}$.
:::

::: proof
By @thm:perm-signed-rank-null, $E W^+ = \sum_k \frac k2 = \frac{n(n+1)}{4}$, and by independence $\operatorname{Var} W^+ = \sum_k \frac{k^2}{4} = \frac{n(n+1)(2n+1)}{24}$.
:::

::: lean prop:perm-signed-rank-moments
:::

For larger $n$, $W^+$ is close to normal with these moments. The product form gives an exact algorithm, which multiplies in one factor $1 + z^k$ at a time.

::: algorithm alg:perm-signed-rank-null (The exact null law of $W^+$)
1. Set $c(0) = 1$ and $c(w) = 0$ for $w = 1, \dots, \frac{n(n+1)}{2}$.
2. For $k = 1, \dots, n$, and for $w$ from $\frac{k(k+1)}{2}$ down to $k$, set $c(w) \leftarrow c(w) + c(w - k)$.
3. Return $P(W^+ = w) = 2^{-n} c(w)$.
:::

The loop over $w$ runs downward so that each $c(w - k)$ is still the count before rank $k$ entered. The work is of order $n^3$. In Go:

```go file=examples/P2/rank/rank.go region=signed-rank-null
c := make([]float64, n*(n+1)/2+1) // c[w] = number of sign patterns with W+ = w
c[0] = 1
for k := 1; k <= n; k++ { // give rank k a sign
    for w := k * (k + 1) / 2; w >= k; w-- {
        c[w] += c[w-k] // rank k positive adds k to W+
    }
}
scale := math.Pow(2, -float64(n))
for w := range c {
    c[w] *= scale
}
return c
```

For $n = 10$ the algorithm gives $P(W^+ \le 8) = \frac{25}{1024} = 0.024$ and $P(W^+ \le 10) = \frac{43}{1024} = 0.042$. A one-sided test at the level 0.05 rejects when $W^+ \le 10$, and a two-sided test at the level 0.05 rejects when $W^+ \le 8$ or $W^+ \ge 47$. @fig:perm-signed-rank-null compares the exact law with the normal approximation.

::: figure fig:perm-signed-rank-null {fig=p2-perm-signed-rank-null width=0.68}
The exact null law of $W^+$ for $n = 10$ (bars), with the normal density of mean 27.5 and variance 96.25 (curve).
:::

::: example ex:perm-darwin (Darwin's maize)
Darwin grew 15 pairs of maize plants in pots, one plant of each pair from a crossed seed and one from a self-fertilized seed, and measured their heights. Fisher analysed the differences, crossed minus self, in eighths of an inch [@fisher1935, Section 21]:
$$ 49, \; -67, \; 8, \; 16, \; 6, \; 23, \; 28, \; 41, \; 14, \; 29, \; 56, \; 24, \; 75, \; 60, \; -48 . $$
The values are those of the data set ZeaMays in the R package HistData. Two differences are negative. Their sizes 67 and 48 have the ranks 14 and 10 among the 15 sizes, so $W^- = 24$ and $W^+ = 120 - 24 = 96$. By @alg:perm-signed-rank-null, $P(W^+ \ge 96) = P(W^+ \le 24) = \frac{676}{32768} = 0.021$, and the two-sided p-value is 0.041. The normal approximation, with mean 60 and standard deviation 17.61, gives $\Phi\bigl(\frac{24.5 - 60}{17.61}\bigr) = 0.022$ for one side. The $t$ test gives $t = 2.15$ and the two-sided p-value 0.050.
:::

## The Hodges-Lehmann estimator

A test gives an estimator: take the value of $\theta$ that the test finds most acceptable. For the signed-rank test this needs a second description of $W^+$. The Walsh averages of the sample are the $\frac{n(n+1)}{2}$ means $\frac{X_i + X_j}{2}$ with $i \le j$.

::: lemma lem:perm-walsh (The signed-rank statistic counts Walsh averages)
With no ties among the sizes, $W^+$ is the number of positive Walsh averages.
:::

::: proof
A Walsh average $\frac{X_i + X_j}{2}$ is positive when the value with the larger size is positive. A positive $X_j$ whose size has the rank $r$ is the larger in size in exactly $r$ pairs $\{i, j\}$, counting the pair with $i = j$. Summing over the positive values gives $W^+$.
:::

::: lean lem:perm-walsh
:::

So the test of $H_0 : \theta = \theta_0$ uses the number of Walsh averages above $\theta_0$. Under the hypothesis this number has its centre at half the averages. The value of $\theta_0$ that puts half the Walsh averages on each side is their median.

::: definition def:perm-hodges-lehmann (Hodges-Lehmann estimator)
The **Hodges-Lehmann estimator** of the centre $\theta$ of a symmetric law is the median of the Walsh averages $\frac{X_i + X_j}{2}$, $1 \le i \le j \le n$.
:::

::: lean def:perm-hodges-lehmann
:::

For Darwin's data the 120 Walsh averages have the median 25 eighths of an inch, which is 3.1 inches (@fig:perm-walsh). The mean is 20.9 and the median 24. The estimate 25 is a little above both. Like the median, the estimator resists a few wild values, and like the mean, it uses all the data. Hodges and Lehmann proposed it in 1963 [@hodges1963].

::: figure fig:perm-walsh {fig=p2-perm-walsh width=0.82}
Darwin's 15 differences (top row) and their 120 Walsh averages (dots below, stacked in bins of width 4). The dashed line is the median of the Walsh averages, 25, the Hodges-Lehmann estimate.
:::

Inverting the test in the same way gives a confidence interval for $\theta$ between two order statistics of the Walsh averages. With $n = 15$ and $P(W^+ \le 25) = 0.024$, the interval from the 26th smallest to the 26th largest Walsh average has the confidence $1 - 2 \cdot 0.024 = 0.952$. For Darwin's data it is $[4.0, 41.5]$ eighths of an inch.

::: check chk:perm-signed-rank
1. Find the null law of $W^+$ for $n = 2$.
2. For the sample $-1.5, 0.4, 2.2, 3.1$, find $W^+$ and the four Walsh averages that involve $-1.5$.
3. Why does the signed-rank test need a symmetric law, while the sign test does not?
:::
