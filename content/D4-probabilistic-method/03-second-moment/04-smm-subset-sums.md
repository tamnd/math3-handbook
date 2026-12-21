---
title: Distinct subset sums
---

No two subsets of $\{1, 2, 4, \dots, 2^{k - 1}\}$ have the same sum, since each integer has one binary expansion. How small can the largest element of such a set be? The second moment gives a lower bound.

::: definition def:smm-distinct-sums (Distinct subset sums)
A set $\{x_1, \dots, x_k\}$ of $k$ positive integers is a **set with distinct subset sums** when its $2^k$ subsets have $2^k$ different sums. Here the empty subset has the sum 0.
:::

For example, $\{3, 5, 6, 7\}$ has distinct subset sums, and $\{1, 2, 3\}$ does not, since $1 + 2 = 3$. What is the least $n$ such that $[n]$ contains a set of $k$ integers with distinct subset sums? We call it the least largest element for $k$. The powers of 2 show that it is at most $2^{k - 1}$. @fig:smm-subset-sums shows sets with smaller largest elements.

::: figure fig:smm-subset-sums {fig=d4-smm-subset-sums width=1}
(a) Sets with distinct subset sums of Conway and Guy, for $k = 1, \dots, 6$ elements. Their largest elements 1, 2, 4, 7, 13 and 24 are the least possible values. (b) The 16 subset sums of $\{3, 5, 6, 7\}$ on the line from 0 to 21. They are all different, and 6 of the 22 numbers from 0 to 21 are missed.
:::

## Counting and the second moment

The first bound comes from counting. All $2^k$ sums of a set in $[n]$ lie in $\{0, 1, \dots, kn\}$, and they are different, so $2^k \le kn + 1$. Thus $n \ge (2^k - 1)/k$, and taking logarithms gives
$$ k \le \log_2 n + \log_2 \log_2 n + O(1) . $$
But most sums lie near the middle. A random subset has a sum with mean $\frac12 \sum x_i$ and a standard deviation of the order $n \sqrt{k}$, not $nk$. Chebyshev's inequality makes this precise.

::: theorem thm:smm-subset-sums (Erdős and Moser)
If $\{x_1, \dots, x_k\} \subseteq [n]$ has distinct subset sums, then
$$ n \ge \frac{2^{k + 1} - 3}{3 \sqrt{3k}} . $$ {#eq:smm-subset-bound}
So $k \le \log_2 n + \frac12 \log_2 \log_2 n + O(1)$.
:::

::: proof
Let $\varepsilon_1, \dots, \varepsilon_k$ be independent, each equal to 0 or 1 with probability $1/2$, and let $X = \sum_i \varepsilon_i x_i$ be the sum of a uniform random subset. Its mean is $m = \frac12 \sum_i x_i$. The terms are independent and $\operatorname{Var}(\varepsilon_i x_i) = x_i^2/4$, so
$$ \sigma^2 = \operatorname{Var} X = \frac14 \sum_{i = 1}^{k} x_i^2 \le \frac{k n^2}{4} . $$
Let $\lambda > 1$. By Chebyshev's inequality, $\mathbb{P}(\lvert X - m \rvert < \lambda \sigma) \ge 1 - 1/\lambda^2$. Now we count. The sums are different, so $X$ takes each integer value with probability $2^{-k}$ or 0. The open interval of length $2 \lambda \sigma$ around $m$ contains at most $2 \lambda \sigma + 1$ integers. So
$$ 1 - \frac{1}{\lambda^2} \le \mathbb{P}(\lvert X - m \rvert < \lambda \sigma) \le \frac{2 \lambda \sigma + 1}{2^k} \le \frac{\lambda n \sqrt{k} + 1}{2^k} . $$
Take $\lambda = \sqrt{3}$, so that $1 - 1/\lambda^2 = 2/3$. Then $2^{k + 1}/3 \le \sqrt{3k} \, n + 1$, which is @eq:smm-subset-bound.

For the second claim, take logarithms in $2^{k + 1} \le 3 \sqrt{3k} \, n + 3 \le 6 \sqrt{3k} \, n$. This gives $k \le \log_2 n + \frac12 \log_2 k + O(1)$. The counting bound gives $k \le 2 \log_2 n$ for all large $n$, so $\frac12 \log_2 k \le \frac12 \log_2 \log_2 n + \frac12$.
:::

For $k = 1, \dots, 7$, the bound @eq:smm-subset-bound on the least largest element is $0.19$, $0.68$, $1.44$, $2.79$, $5.25$, $9.82$ and $18.40$. The true values are 1, 2, 4, 7, 13, 24 and 44. The bound grows like $2^k / \sqrt{k}$, while the ratio of the true value to $2^k$ falls slowly, from $1/2$ to $0.34$.

P. Erdős and L. Moser proved this bound. Erdős conjectured that the least largest element is at least $c \, 2^k$ for a constant $c > 0$, and the conjecture is open. J. H. Conway and R. K. Guy found a sequence of sets with distinct subset sums in 1968. Their largest elements are 1, 2, 4, 7, 13, 24, 44, 84, 161, 309, and so on, and they are less than $2^k/3$ for $8 \le k \le 14$. So the truth lies between $c \, 2^k / \sqrt{k}$ and $2^k / 3$ for these $k$.

## Search for the least largest element

A search finds the least largest element for small $k$.

::: algorithm alg:smm-subset-sums (Least largest element)
1. for $n = k, k + 1, \dots$: put $n$ in the set $S$, and keep the set $\Sigma$ of the subset sums of $S$
2. add elements $x$ smaller than the last element, in decreasing order; skip $x$ if $x + \Sigma$ meets $\Sigma$, since then two subsets have the same sum
3. leave a branch if the $r$ elements still to add, each at most $x$, cannot bring the sum of $S$ up to $2^k - 1$
4. return the first $n$ and the first set $S$ with $k$ elements
:::

Step 3 holds because the $2^k$ different sums lie between 0 and the sum of the set. The program `MinLargest` keeps $\Sigma$ as a set of bits, and adding $x$ shifts it by $x$.

```go file=examples/D4/secondmoment/secondmoment.go region=subset-sums
if total+r*x-r*(r-1)/2 < 1<<k-1 {
    return nil
}
moved := shift(sums, x)
if count(and(moved, sums)) > 0 {
    continue
}
```

The test checks `MinLargest` for $k \le 7$, and it checks that `DistinctSums` accepts $\{3, 5, 6, 7\}$ and rejects $\{1, 2, 3\}$. The time of the search grows fast with $k$.

::: check chk:smm-subset-sums
1. Does $\{2, 3, 4\}$ have distinct subset sums? Does $\{2, 3, 5\}$?
2. In the proof of @thm:smm-subset-sums, why does $X$ take each value with probability $2^{-k}$ or 0?
3. Compute the bound of @eq:smm-subset-bound for $k = 10$, and compare it with $(2^{10} - 1)/10$.
:::
