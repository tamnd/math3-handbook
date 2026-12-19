---
title: Sums of terms with different laws
---

The cycles of a random permutation give a sum of independent terms with different laws. This section proves that, and then sets up the general frame: a triangular array, with one row of independent terms for each $n$.

## Cycles and records

A permutation $\pi$ of $[n] = \{1, \ldots, n\}$ splits $[n]$ into cycles (@def:cycle-decomposition). Let $K_n$ be the number of cycles of a uniform random permutation. By @def:stirling-first, exactly $c(n, k)$ of the $n!$ permutations have $k$ cycles, so $\mathbb{P}(K_n = k) = c(n, k)/n!$. For $n = 10$ the Go program gives
$$ c(10, 1), \ldots, c(10, 10) = 362880, \ 1026576, \ 1172700, \ 723680, \ 269325, \ 63273, \ 9450, \ 870, \ 45, \ 1 , $$
with the sum $3\,628\,800 = 10!$. The most likely number of cycles is $3$, with the probability $1172700/10! = 0.3232$.

::: proposition prop:lind-cycles (The cycles as a sum of indicators)
Let $I_1, \ldots, I_n$ be independent, with $\mathbb{P}(I_k = 1) = 1/k = 1 - \mathbb{P}(I_k = 0)$. Then $K_n$ has the law of $I_1 + \cdots + I_n$. In particular
$$ \mathbb{E} K_n = H_n = \sum_{k=1}^{n} \frac1k , \qquad \operatorname{Var} K_n = s_n^2 = \sum_{k=1}^{n} \frac1k \Big(1 - \frac1k\Big) = H_n - \sum_{k=1}^{n} \frac{1}{k^2} . $$
:::

::: proof
The generating function of $K_n$ is $\sum_k \mathbb{P}(K_n = k) x^k = \frac{1}{n!} \sum_k c(n, k) x^k$. By @prop:ptn-rising-expansion this is
$$ \frac{x (x + 1) \cdots (x + n - 1)}{n!} = \prod_{k=1}^{n} \frac{x + k - 1}{k} = \prod_{k=1}^{n} \Big( 1 - \frac1k + \frac1k x \Big) . $$
The factor $1 - 1/k + x/k$ is the generating function of $I_k$. By @thm:pgf-sum-independent, the product is the generating function of $I_1 + \cdots + I_n$. Two laws on $\{0, \ldots, n\}$ with the same generating polynomial have the same masses, so the laws agree. The mean and the variance add over independent terms.
:::

The proof says nothing about which cycle is which, but there is a direct picture. Build the permutation by writing its cycles one element at a time. At step $k$, close the current cycle with the probability $1/(n - k + 1)$. The record count of @ex:clt-records has the same law, since the $k$-th position is a record with the probability $1/k$, independently of the others. The Go program also counts the records in the $20\,000$ shuffles of the opening, and their mean is $7.5049$, close to $H_{1000} = 7.4855$.

The table gives the exact mean and standard deviation, from the law computed by @alg:lind-cycles.

| $n$ | $10$ | $100$ | $1000$ | $10\,000$ |
| --- | --- | --- | --- | --- |
| $H_n$ | $2.9290$ | $5.1874$ | $7.4855$ | $9.7876$ |
| $s_n$ | $1.1744$ | $1.8848$ | $2.4169$ | $2.8536$ |

Both grow like $\log n$ and $\sqrt{\log n}$, since $H_n = \log n + 0.5772 + O(1/n)$ and $\sum 1/k^2 \to \pi^2/6$. The variance is a sum of $n$ terms, each at most $\frac14$, and it grows without bound. This makes a normal limit possible, but the growth is slow.

::: algorithm alg:lind-cycles (The exact law of a sum of indicators)
Given $n$, start with the law $p = (1)$ of the empty sum. For $k = 1, \ldots, n$, replace $p_j$ by $(1 - q) p_j + q p_{j-1}$ with $q = 1/k$, from the top index down. Return $p_0, \ldots, p_n$, the law of $I_1 + \cdots + I_n$.

```go file=examples/P3/clt/clt.go region=cycles
p := make([]float64, n+1)
p[0] = 1
for k := 1; k <= n; k++ {
    q := 1 / float64(k)
    for j := k; j >= 1; j-- {
        p[j] = (1-q)*p[j] + q*p[j-1]
    }
    p[0] *= 1 - q
}
return p
```
:::

The loop takes $O(n^2)$ operations. The function `CycleCount` of the same file simulates one shuffle: it follows each cycle, marks its elements as seen, and counts the cycles.

## Triangular arrays

The standardized number of cycles is $(K_n - H_n)/s_n = \sum_k (I_k - 1/k)/s_n$. Its terms depend on $n$ through $s_n$. So the right frame has a new row of terms for each $n$.

::: definition def:lind-array (Triangular array)
A **triangular array** is a family of random variables $X_{n,k}$, for $n \ge 1$ and $1 \le k \le k_n$, such that for each $n$ the row $X_{n,1}, \ldots, X_{n,k_n}$ is independent, and
$$ \mathbb{E} X_{n,k} = 0 , \qquad \sigma_{n,k}^2 = \mathbb{E} X_{n,k}^2 < \infty , \qquad \sum_{k=1}^{k_n} \sigma_{n,k}^2 = 1 . $$
The row sum is $S_n = X_{n,1} + \cdots + X_{n,k_n}$, with the mean $0$ and the variance $1$.
:::

The terms of different rows need not be independent, and they may live on different probability spaces, since only the law of each $S_n$ matters. In the usual case one sequence $Y_1, Y_2, \ldots$ of independent variables with the means $\mu_k$ and the variances $v_k$ gives the array
$$ X_{n,k} = \frac{Y_k - \mu_k}{s_n} , \qquad s_n^2 = \sum_{k=1}^{n} v_k , \qquad k_n = n . $$ {#eq:lind-sequence-array}
Here are the arrays of this chapter.

1. Cycles: $Y_k = I_k$, with $\mu_k = 1/k$ and $v_k = (1/k)(1 - 1/k)$.
2. Weighted signs: $Y_k = a_k \varepsilon_k$ with fair signs $\varepsilon_k = \pm 1$ and real weights $a_k$, so $\mu_k = 0$ and $v_k = a_k^2$.
3. One heavy term: the row $n$ has $n$ fair signs times $1/(2\sqrt{n})$, which together have the variance $\frac14$, and one more fair sign times $\sqrt{3}/2$, with the variance $\frac34$.
4. Rare large values: $Y_k = \pm k$ with the probability $1/(2k^2)$ each, and $Y_k = 0$ otherwise. Each $Y_k$ has the mean $0$ and the variance $1$, so $s_n = \sqrt{n}$.

Array 3 is not of the form @eq:lind-sequence-array: its row $n$ has $n + 1$ terms, and the small terms shrink as $n$ grows. @fig:lind-array compares the arrays.

::: figure fig:lind-array {fig=p3-lind-array width=1.0 panels=2}
(a) The distribution function of $(K_n - H_n)/s_n$ for $n = 10$ and $n = 1000$ (steps), against $\Phi$ (dashed). (b) The largest share $\max_k \sigma_{n,k}^2$ of the variance, against $\log_{10} n$, for the cycles, the signs with $a_k = k$, and the array with one heavy term. Only the last stays away from $0$.
:::

::: example ex:lind-shares (The largest share of the variance)
For the cycles, $v_1 = 0$, and the largest $v_k$ is $v_2 = \frac14$, so the largest share is $1/(4 s_n^2)$. It is $0.181$ for $n = 10$ and $0.043$ for $n = 1000$, and it tends to $0$ like $1/(4 \log n)$. For the signs with $a_k = k$, the largest share is $n^2 / \sum_k k^2 = 6n/((n + 1)(2n + 1))$, close to $3/n$. For the heavy array, the largest share is $\frac34$ for every $n$. For the rare values, each share is $1/n$.
:::

::: check chk:lind-arrays
1. Use @prop:lind-cycles to compute $\mathbb{P}(K_3 = k)$ for $k = 1, 2, 3$, and check the values by listing the $6$ permutations of $[3]$.
2. Write the cycle array for $n = 3$ in the form @eq:lind-sequence-array. Which term is $0$?
3. In array 4, show that $\operatorname{Var} Y_k = 1$, and show that $\mathbb{P}(Y_k \ne 0 \text{ for some } k > m) \le 1/m$.
:::
