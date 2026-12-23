---
title: Euler's recurrence for p(n)
---

The pentagonal number theorem gives the inverse of the generating function of $p(n)$ as a sparse series. Multiply the two, and you get a recurrence for $p(n)$ with about $\sqrt{n}$ terms. This section proves it, turns it into an algorithm, and uses the same theorem for a second recurrence, for the sum of the divisors of $n$.

## The recurrence

::: theorem thm:ptid-euler-recurrence (Euler's recurrence)
Put $p(m) = 0$ for $m < 0$. For each $n \ge 1$,
$$ p(n) = \sum_{k \ge 1} (-1)^{k+1} \Bigl( p\bigl(n - \tfrac{k(3k-1)}{2}\bigr) + p\bigl(n - \tfrac{k(3k+1)}{2}\bigr) \Bigr) , $$ {#eq:ptid-euler-recurrence}
that is, $p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + p(n - 12) + p(n - 15) - \dots$.
:::

::: proof
By @eq:ptid-euler-product, $(q; q)_\infty \cdot \sum_{m \ge 0} p(m) q^m = 1$. Write the first factor with @eq:ptid-pentagonal, and compare the coefficients of $q^n$ for $n \ge 1$:
$$ \sum_{k = -\infty}^{\infty} (-1)^k \, p\bigl(n - k(3k - 1)/2\bigr) = 0 . $$
The term $k = 0$ is $p(n)$. Move the other terms to the right side, and group $k$ with $-k$.
:::

::: lean thm:ptid-euler-recurrence
:::

The sum stops when the pentagonal numbers pass $n$. For $n = 30$ the generalized pentagonal numbers up to 30 are $1, 2, 5, 7, 12, 15, 22, 26$, and
$$ p(30) = p(29) + p(28) - p(25) - p(23) + p(18) + p(15) - p(8) - p(4) . $$
With the values $4565, 3718, 1958, 1255, 385, 176, 22, 5$ this is $5604$. @fig:ptid-recurrence marks these eight terms on the graph of $p(n)$.

::: figure fig:ptid-recurrence {fig=d2-ptid-recurrence width=0.95}
The partition numbers $p(n)$ for $n \le 60$, on a logarithmic scale. The eight terms of @eq:ptid-euler-recurrence for $p(30) = 5604$ are coloured: filled for the terms with the sign $+$ and hollow for those with $-$. The largest terms come from the smallest pentagonal numbers.
:::

The terms with large $p$ come first, and the sum of the first two already exceeds $p(n)$. The signs in pairs, $+ + - - + + \dots$, make the partial sums swing above and below $p(n)$, with smaller swings each time. This proves nothing, but it shows how the terms cancel.

## An algorithm

The recurrence computes $p(0), p(1), \dots, p(n)$ in order. The value $p(m)$ needs the generalized pentagonal numbers up to $m$. There are about $2\sqrt{2m/3}$ of them, since $k(3k - 1)/2 \le m$ means $k \lesssim \sqrt{2m/3}$.

::: algorithm alg:ptid-euler-recurrence (Partition numbers by Euler's recurrence)
1. input: $n \ge 0$
2. $p_0 \leftarrow 1$
3. for $m = 1, 2, \dots, n$:
4. | $s \leftarrow 0$
5. | for $k = 1, 2, \dots$ while $k(3k - 1)/2 \le m$:
6. | | for $g$ in $k(3k - 1)/2$, $k(3k + 1)/2$ with $g \le m$:
7. | | | if $k$ is odd: $s \leftarrow s + p_{m-g}$, else $s \leftarrow s - p_{m-g}$
8. | $p_m \leftarrow s$
9. return $p_0, \dots, p_n$
:::

The algorithm makes about $\frac{4}{3}\sqrt{2/3} \, n^{3/2}$ additions and subtractions. The method of @alg:partition-numbers multiplies by the $n$ factors $1/(1 - q^j)$ and makes about $n^2/2$ additions, so the recurrence is faster by a factor of order $\sqrt{n}$. Both work with big integers, since $p(n)$ has about $1.1 \sqrt{n}$ decimal digits. The function `Numbers` of `examples/D2/partitions` follows the algorithm with the type `big.Int`:

```go file=examples/D2/partitions/partitions.go region=recurrence
p[0] = big.NewInt(1)
for m := 1; m <= n; m++ {
    s := new(big.Int)
    for k := 1; Pentagonal(k) <= m; k++ {
        for _, g := range []int{Pentagonal(k), Pentagonal(-k)} {
            if g > m {
                continue
            }
            if k%2 == 1 {
                s.Add(s, p[m-g])
            } else {
                s.Sub(s, p[m-g])
            }
        }
    }
    p[m] = s
}
```

The tests compare `Numbers` with the product of the series $1/(1 - q^j)$ for $n \le 1000$, and with the number of partitions listed one by one for $n \le 30$. They also check the values
$$ \begin{gathered} p(100) = 190569292 , \quad p(200) = 3972999029388 , \\ p(1000) = 24061467864032622473692149727991 . \end{gathered} $$
D1 computed $p(n)$ in `examples/D1/partitions` by the product. That program and this one agree, and the theorem of the previous section explains why.

## MacMahon's table

In 1918 G. H. Hardy and S. Ramanujan found a formula that gives $p(n)$ as a sum of terms that grow like $\exp(\pi\sqrt{2n/3})$ [@hardyramanujan1918]. To test it they needed exact values. P. A. MacMahon computed $p(n)$ for all $n \le 200$ by hand with Euler's recurrence, and the paper prints his table. The value $p(200) = 3972999029388$ came out of the formula with an error of about 0.004, so the first eight terms of the formula and the recurrence gave the same integer. A machine checks the same table in a few milliseconds with @alg:ptid-euler-recurrence. Chapter 11 returns to the growth of $p(n)$ and to the formula of Hardy and Ramanujan.

## The sum of divisors

Let $\sigma(n)$ be the sum of the positive divisors of $n$, so $\sigma(6) = 1 + 2 + 3 + 6 = 12$. This function comes from multiplication and $p(n)$ comes from addition, but Euler found that $\sigma(n)$ satisfies the recurrence of $p(n)$ with one change.

::: theorem thm:ptid-sigma-recurrence (Euler's recurrence for the sum of divisors) {lean="none: needs the logarithmic derivative of the Euler product"}
Put $\sigma(m) = 0$ for $m < 0$. For each $n \ge 1$,
$$ \sigma(n) = \sum_{k \ge 1} (-1)^{k+1} \Bigl( \sigma\bigl(n - \tfrac{k(3k-1)}{2}\bigr) + \sigma\bigl(n - \tfrac{k(3k+1)}{2}\bigr) \Bigr) , $$ {#eq:ptid-sigma-recurrence}
where a term $\sigma(0)$ is read as $n$.
:::

::: proof
Fix $N \ge n$ and let $P(q) = (q; q)_N$, a polynomial. By the product rule for derivatives,
$$ q P'(q) = P(q) \sum_{j=1}^{N} \frac{-j q^j}{1 - q^j} = -P(q) \sum_{j=1}^{N} \sum_{i \ge 1} j q^{ij} . $$
The coefficient of $q^m$ in the double sum is the sum of the divisors $j \le N$ of $m$, which is $\sigma(m)$ for $m \le N$. Write $P(q) = \sum_i e_i q^i$. The factors with $j > N$ do not affect the coefficients up to $q^N$, so by @eq:ptid-pentagonal $e_i = (-1)^k$ when $i = k(3k - 1)/2 \le N$, and $e_i = 0$ for the other $i \le N$. The coefficient of $q^n$ gives
$$ n e_n = -\sum_{i=0}^{n-1} e_i \, \sigma(n - i) , \qquad \text{so} \qquad \sigma(n) = -\sum_{i=1}^{n-1} e_i \, \sigma(n - i) - n e_n , $$
since $e_0 = 1$. The term $-n e_n$ is nonzero only when $n = k(3k \mp 1)/2$, and then it is $(-1)^{k+1} n$. This is the term $\sigma(0)$ read as $n$, with its sign in @eq:ptid-sigma-recurrence.
:::

For $n = 12$ the recurrence gives
$$ \sigma(12) = \sigma(11) + \sigma(10) - \sigma(7) - \sigma(5) + 12 = 12 + 18 - 8 - 6 + 12 = 28 , $$
and indeed $1 + 2 + 3 + 4 + 6 + 12 = 28$. Euler called the result a most extraordinary law of numbers. The proof shows why it holds: $\sigma(n)$ enters through the logarithmic derivative of $(q; q)_\infty$, and the pentagonal theorem makes that product sparse. T1 studies $\sigma(n)$ with the tools of number theory.

::: check chk:ptid-recurrence
1. Compute $p(13)$ from the values $p(0), \dots, p(12)$ of D1 Chapter 7.
2. How many terms does @eq:ptid-euler-recurrence have for $n = 100$?
3. Compute $\sigma(13)$ by @eq:ptid-sigma-recurrence.
:::
