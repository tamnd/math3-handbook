---
title: Integer partitions
---

In how many ways can we write 5 as a sum of positive integers, when the order of the terms does not matter? There are seven: $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$, $2 + 2 + 1$, $2 + 1 + 1 + 1$ and $1 + 1 + 1 + 1 + 1$. This is the problem of making change once more, with a coin of each value $1, 2, 3, \dots$. The twelvefold way of Chapter 2 met these sums in the cells of identical balls and identical boxes (@fig:twelvefold-way).

::: definition def:integer-partition (Integer partition)
Let $n \ge 0$ be an integer. An **integer partition** of $n$ is a finite list $\lambda = (\lambda_1, \lambda_2, \dots, \lambda_\ell)$ of positive integers with $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_\ell$ and $\lambda_1 + \dots + \lambda_\ell = n$. The $\lambda_i$ are its parts. We write $p(n)$ for the number of integer partitions of $n$.
:::

::: lean def:integer-partition
:::

The parts are listed from the largest to the smallest, so each way to write $n$ as a sum, with the order ignored, gives exactly one list. We also write a partition as a sum, as $3 + 1 + 1$. The number 0 has one partition, the empty list, so $p(0) = 1$. The first values are
$$ p(0), p(1), \dots, p(12) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77 . $$
These are not the set partitions of F1 Chapter 6, which split a set into blocks; Chapter 8 compares the two kinds.

A partition has a picture. Its Ferrers diagram has a row of $\lambda_i$ cells for the part $\lambda_i$, the rows from the top down and flush left. @fig:gf-ferrers shows the seven partitions of 5. Chapter 8 reads the diagrams by columns, and this gives a second partition of the same number.

::: figure fig:gf-ferrers {fig=d1-ferrers width=0.95}
The Ferrers diagrams of the seven partitions of 5. A partition has one row of cells for each part, with the largest part on top. Each diagram has 5 cells.
:::

## Euler's product

A partition of $n$ is fixed by the numbers $m_k$ of its parts equal to $k$, for $k = 1, 2, \dots$, and these numbers satisfy $1 \cdot m_1 + 2 \cdot m_2 + 3 \cdot m_3 + \dots = n$. For the partitions with parts at most $K$, @prop:gf-change with the values $1, \dots, K$ gives
$$ \sum_{n \ge 0} p_{\le K}(n) \, x^n = \prod_{k=1}^{K} \frac{1}{1 - x^k} , $$ {#eq:gf-partitions-at-most}
where $p_{\le K}(n)$ is the number of partitions of $n$ with all parts at most $K$. A partition of $n$ has no part larger than $n$. So $p_{\le K}(n) = p(n)$ for each $K \ge n$, and the coefficient of $x^n$ in @eq:gf-partitions-at-most does not change once $K \ge n$.

We use this to define an infinite product of series. Let $B_1(x), B_2(x), \dots$ be series, and suppose that for each $n$ the coefficient of $x^n$ in $B_1(x) \cdots B_K(x)$ is the same for all large $K$. Then $\prod_{k \ge 1} B_k(x)$ is the series whose coefficient of $x^n$ is this common value. With this meaning, we have proved the theorem of Euler.

::: theorem thm:euler-partition-product (Euler's product for partitions)
The generating function of the partition numbers is
$$ \sum_{n \ge 0} p(n) \, x^n = \prod_{k \ge 1} \frac{1}{1 - x^k} = \frac{1}{(1 - x)(1 - x^2)(1 - x^3) \cdots} . $$ {#eq:gf-euler-product}
:::

::: lean thm:euler-partition-product
:::

The same argument counts the partitions with other conditions on the parts. If the parts must lie in a set $S$ of positive integers, keep only the factors $\frac{1}{1 - x^k}$ with $k \in S$. If each part may occur at most once, a part $k$ is used $m_k = 0$ or $1$ times. Then the factor for $k$ is $1 + x^k$, and
$$ \sum_{n \ge 0} q(n) \, x^n = \prod_{k \ge 1} (1 + x^k) , $$ {#eq:gf-distinct-product}
where $q(n)$ counts the partitions of $n$ into distinct parts. The coefficient of $x^n$ in $\prod_{k=1}^{K} (1 + x^k)$ again stops changing when $K \ge n$.

## Odd parts and distinct parts

The partitions of 6 into odd parts are $5 + 1$, $3 + 3$, $3 + 1 + 1 + 1$ and $1 + 1 + 1 + 1 + 1 + 1$. The partitions of 6 into distinct parts are $6$, $5 + 1$, $4 + 2$ and $3 + 2 + 1$. There are four of each kind, and this is no accident.

::: theorem thm:odd-equals-distinct (Odd parts and distinct parts)
For each $n \ge 0$, the number of partitions of $n$ into odd parts equals the number of partitions of $n$ into distinct parts.
:::

::: proof
For each $k \ge 1$, $1 + x^k = \frac{1 - x^{2k}}{1 - x^k}$, because $(1 + x^k)(1 - x^k) = 1 - x^{2k}$. Fix $K \ge 1$ and multiply over $k = 1, \dots, K$:
$$ \prod_{k=1}^{K} (1 + x^k) = \frac{(1 - x^2)(1 - x^4) \cdots (1 - x^{2K})}{(1 - x)(1 - x^2) \cdots (1 - x^K)} . $$
Each factor $1 - x^{j}$ of the denominator with $j$ even cancels against the factor $1 - x^{j}$ of the numerator, since $j \le K \le 2K$. What remains is
$$ \prod_{k=1}^{K} (1 + x^k) = \prod_{\substack{j \le K \\ j \text{ odd}}} \frac{1}{1 - x^j} \cdot \prod_{K < 2k \le 2K} (1 - x^{2k}) . $$
The last product is 1 plus terms of degree greater than $K$. Compare the coefficients of $x^n$ on the two sides for $n \le K$. The partitions of $n$ into distinct parts at most $K$ are as many as the partitions of $n$ into odd parts at most $K$. Since $n \le K$, the bound $K$ on the parts is no condition, and the theorem follows.
:::

::: lean thm:odd-equals-distinct
:::

The proof is a computation with series, and it gives no hint how to turn a partition of one kind into a partition of the other kind. J. W. L. Glaisher found such a bijection in 1883 [@glaisher1883]. It uses two facts. Each positive integer can be written in exactly one way as $m \cdot 2^j$ with $m$ odd and $j \ge 0$, and in exactly one way as a sum of distinct powers of 2, its binary form.

::: proof (Glaisher's proof)
Let $\lambda$ be a partition of $n$ into odd parts, and let the odd part $m$ occur $r_m$ times. Write $r_m$ in binary, as a sum of distinct powers $2^{j}$. Replace the $r_m$ parts $m$ by the parts $m \cdot 2^{j}$, one for each power $2^j$ in $r_m$. The sum of the parts does not change, since $\sum_j m 2^j = m r_m$. The new parts are distinct: two of them are $m 2^j$ and $m' 2^{j'}$ with $m$ and $m'$ odd, and if they are equal, then $m = m'$ and $j = j'$. Conversely, let $\mu$ be a partition of $n$ into distinct parts. Write each part as $m 2^j$ with $m$ odd, and replace it by $2^j$ parts $m$. This gives a partition into odd parts. For each odd $m$, the parts $m 2^j$ of $\mu$ have distinct $j$, so they give $r_m = \sum 2^j$ parts $m$, and the binary form of $r_m$ gives the same parts back. So the two maps undo each other, and they are bijections.
:::

@fig:gf-glaisher shows the map on the partition $5 + 3 + 3 + 1 + 1 + 1 + 1$ of 15. The part 5 occurs once and stays. The part 3 occurs $2 = 2^1$ times and becomes $3 \cdot 2 = 6$. The part 1 occurs $4 = 2^2$ times and becomes $1 \cdot 4 = 4$. The image is $6 + 5 + 4$.

::: figure fig:gf-glaisher {fig=d1-odd-distinct width=0.9}
Glaisher's bijection on the partition $5 + 3 + 3 + 1 + 1 + 1 + 1$ of 15 into odd parts. Equal parts are joined in groups whose sizes are the powers of 2 in their number: the two parts 3 make one part 6, and the four parts 1 make one part 4. The image $6 + 5 + 4$ has distinct parts.
:::

## Computing the partition numbers

Euler's product also gives an algorithm. Start with the series 1 and multiply by $\frac{1}{1 - x^k}$ for $k = 1, 2, \dots, n$, keeping the coefficients up to $x^n$. Multiplication by $\frac{1}{1 - x^k}$ is the inverse of multiplication by $1 - x^k$. If $B(x) = \frac{A(x)}{1 - x^k}$, then $B(x) = A(x) + x^k B(x)$, that is, $b_m = a_m + b_{m-k}$. Going through $m = k, k + 1, \dots, n$ in increasing order, the value $b_{m-k}$ is already known when we need it. So the update can overwrite the coefficients in place.

::: algorithm alg:partition-numbers (Partition numbers)
1. given $n \ge 0$
2. set $r_0 = 1$ and $r_m = 0$ for $1 \le m \le n$
3. for $k$ from 1 to $n$
4. | for $m$ from $k$ to $n$
5. | | set $r_m = r_m + r_{m-k}$
6. return $r_0, \dots, r_n$, which are $p(0), \dots, p(n)$
:::

::: lean alg:partition-numbers
:::

After the pass for $k$, the number $r_m$ is $p_{\le k}(m)$, the number of partitions of $m$ with parts at most $k$, by @eq:gf-partitions-at-most. The algorithm makes about $n^2/2$ additions. The numbers grow fast, so the Go version in `examples/D1/partitions` uses the big integers of the package `math/big`:

```go file=examples/D1/partitions/partitions.go region=dp
row := make([]*big.Int, n+1)
for m := range row {
    row[m] = big.NewInt(0)
}
row[0].SetInt64(1) // the empty partition

// multiply by 1/(1 - x^k) for k = 1, ..., n
for k := 1; k <= n; k++ {
    for m := k; m <= n; m++ {
        row[m].Add(row[m], row[m-k]) // use the part k once more
    }
}
return row
```

The same package computes $p(n)$ in a second way, by Euler's pentagonal recurrence of @exr:gf-pentagonal, and the tests check that the two ways agree for $n \le 1000$. They also check @thm:odd-equals-distinct for $n \le 200$, by the same loop with the factors of @eq:gf-distinct-product and of the odd parts. The example in the package prints $p(100)$ and $p(200)$, then $p(1000)$ and its number of digits:

```text
190569292 3972999029388
24061467864032622473692149727991 32
```

So $p(n)$ grows much more slowly than $2^n$, but faster than each power of $n$. G. H. Hardy and S. Ramanujan found its growth in 1918 [@hardyramanujan1918]:
$$ p(n) \approx \frac{1}{4n\sqrt{3}} \, e^{\pi \sqrt{2n/3}} , $$
in the sense that the quotient of the two sides tends to 1. @fig:gf-partition-growth compares the two sides. For $n = 1000$ the quotient is about $0.986$.

::: figure fig:gf-partition-growth {fig=d1-partition-growth width=0.85}
The partition numbers $p(n)$ for $n \le 200$, on a logarithmic scale, as dots. The curve is the estimate of Hardy and Ramanujan. The quotient of $p(n)$ by the estimate lies between 0.9 and 1 for $100 \le n \le 200$ and tends to 1.
:::

::: check chk:gf-partitions
1. List the partitions of 7 into distinct parts and the partitions of 7 into odd parts.
2. Apply Glaisher's map to $3 + 3 + 3 + 1 + 1$, and its inverse to $12 + 5$.
3. Use @alg:partition-numbers by hand to find $p_{\le 2}(m)$ for $m \le 6$.
:::
