---
title: The pentagonal number theorem
---

The product $(q; q)_\infty = (1 - q)(1 - q^2)(1 - q^3) \cdots$ is the inverse of the generating function of $p(n)$. Euler multiplied out its first factors and found
$$ (q; q)_\infty = 1 - q - q^2 + q^5 + q^7 - q^{12} - q^{15} + q^{22} + q^{26} - \dots . $$
Most coefficients are 0, the others are $\pm 1$, and the signs come in pairs. This section names the exponents, proves the pattern with an involution of F. Franklin, and so completes @exr:gf-pentagonal.

## Pentagonal numbers

::: definition def:ptid-pentagonal-number (Pentagonal number)
For an integer $k \ge 1$, the **pentagonal number** with index $k$ is $k(3k - 1)/2$. For every integer $k$, the numbers $k(3k - 1)/2$ are the generalized pentagonal numbers.
:::

::: lean def:ptid-pentagonal-number
:::

The pentagonal numbers are $1, 5, 12, 22, 35, \dots$. They count the dots in the nested pentagons of @fig:ptid-pentagonal-numbers. The pentagon with index $k$ has $k$ dots on each side, and it adds $3k - 2$ new dots to the pentagon before it, so the total is $1 + 4 + 7 + \dots + (3k - 2) = k(3k - 1)/2$. For $k = -j$ with $j \ge 1$ the formula gives $j(3j + 1)/2$, so the generalized pentagonal numbers are
$$ 0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, \dots , $$
the values at $k = 0, 1, -1, 2, -2, 3, -3, \dots$. Two different integers $k$ and $j$ never give the same value: $k(3k - 1) = j(3j - 1)$ means $(k - j)(3k + 3j - 1) = 0$, and $3k + 3j - 1 \ne 0$.

::: figure fig:ptid-pentagonal-numbers {fig=d2-ptid-pentagonal-numbers width=0.7}
The pentagonal numbers $1, 5, 12, 22$ as nested pentagons of dots. All the pentagons share one corner and the two sides at it. The pentagon with index $k$ has $k$ dots on each side, and its new dots are coloured. The layers add $1, 4, 7$ and $10$ dots.
:::

::: theorem thm:ptid-pentagonal (Euler's pentagonal number theorem)
As formal power series in $q$,
$$ \prod_{j \ge 1} (1 - q^j) = \sum_{k = -\infty}^{\infty} (-1)^k q^{k(3k-1)/2} = 1 + \sum_{k \ge 1} (-1)^k \bigl( q^{k(3k-1)/2} + q^{k(3k+1)/2} \bigr) . $$ {#eq:ptid-pentagonal}
:::

::: lean thm:ptid-pentagonal
:::

This is the **pentagonal number theorem**. The coefficient of $q^n$ in $(q; q)_\infty$ is $(-1)^k$ when $n = k(3k - 1)/2$ for an integer $k$, and 0 for the other $n$. Only one $k$ can occur, since the generalized pentagonal numbers are distinct. On the right of @eq:ptid-pentagonal, only the terms with $|k| \le n$ affect the coefficient of $q^n$, so the sum is a formal power series.

## The product as a signed sum

Expand the product. A term of $(1 - q)(1 - q^2) \cdots$ picks $-q^j$ from a finite set of factors and 1 from the others. The exponents picked form a partition $\lambda$ into distinct parts, and the term is $(-1)^{\ell(\lambda)} q^{|\lambda|}$, where $\ell(\lambda)$ is the number of parts. So
$$ (q; q)_\infty = \sum_{\lambda \text{ with distinct parts}} (-1)^{\ell(\lambda)} q^{|\lambda|} . $$ {#eq:ptid-signed-distinct}
The coefficient of $q^n$ is a signed sum over the set $D_n$ of partitions of $n$ into distinct parts, with the sign $(-1)^{\ell(\lambda)}$. It is the number of partitions of $n$ into an even number of distinct parts minus the number into an odd number. By @thm:invol-signed-sum, we can compute such a sum with a sign-reversing involution (@def:invol-sign-reversing): the sum equals the signed count of the fixed points.

For $n = 7$ the set $D_7$ has five members: $7$ and $6 + 1$, $5 + 2$ and $4 + 2 + 1$, and $4 + 3$. The first four come in pairs whose numbers of parts differ by one. The last one is left, with the sign $+1$, and indeed $7$ is a generalized pentagonal number with $k = -2$. Franklin's map makes these pairs for every $n$.

## Franklin's involution

Let $\lambda = (\lambda_1 > \lambda_2 > \dots > \lambda_r)$ have distinct parts, with $r \ge 1$. Its base is the smallest part $s = \lambda_r$, the bottom row of the Ferrers diagram. Its slope is the longest run of consecutive parts from the top: $t$ is the largest number with $\lambda_i = \lambda_1 - i + 1$ for $i \le t$. The slope is the diagonal line through the last cells of the first $t$ rows, as in @fig:ptid-franklin. **Franklin's involution** $\varphi$ moves one to the place of the other.

- Move A, when $s \le t$: remove the base, and add one cell to each of the $s$ largest parts.
- Move B, when $s > t$: remove the last cell of each of the $t$ largest parts, and add a new smallest part $t$.

The moves fail in two cases. If $t = r$ and $s = r$, move A would need $s$ rows other than the base, but there are only $r - 1$. If $t = r$ and $s = r + 1$, move B would make a new smallest part $t$ equal to the old base less one, which is $r$ again, so two parts would be equal. In both cases we put $\varphi(\lambda) = \lambda$, and we put $\varphi(\varnothing) = \varnothing$.

::: figure fig:ptid-franklin {fig=d2-ptid-franklin width=0.9}
Franklin's involution on two partitions of 21. On the left, $7 + 6 + 5 + 3$ has the base $s = 3$, filled, and the slope $t = 3$, marked by a line. Since $s \le t$, move A puts the base on the slope and gives $8 + 7 + 6$. On the right, $8 + 7 + 6$ has $s = 6 > t = 3$, and move B takes the slope off as a new base. The cells that move are coloured.
:::


The two exceptions are drawn in @fig:ptid-franklin-exceptions. In the first, the $r$ parts are consecutive and the smallest is $r$, so $\lambda = (2r - 1) + (2r - 2) + \dots + r$, a partition of $r(3r - 1)/2$. In the second, $\lambda = 2r + (2r - 1) + \dots + (r + 1)$, a partition of $r(3r + 1)/2$. Both have the sign $(-1)^r$.

::: figure fig:ptid-franklin-exceptions {fig=d2-ptid-franklin-exceptions width=0.7}
The two partitions with three parts on which both moves fail: $5 + 4 + 3$ of 12 and $6 + 5 + 4$ of 15. The slope runs through all the rows and meets the base, coloured, in its last cell. In the first $s = t = r$, and in the second $s = t + 1$ and $t = r$.
:::

::: proposition prop:ptid-franklin-involution (Franklin's involution) {lean="none: a long case analysis on `Nat.Partition`"}
For each $n \ge 0$, the map $\varphi$ is a sign-reversing involution of $D_n$. Its only fixed point is $(2k - 1) + \dots + k$ when $n = k(3k - 1)/2$ with $k \ge 1$, the partition $2k + \dots + (k + 1)$ when $n = k(3k + 1)/2$ with $k \ge 1$, and $\varnothing$ when $n = 0$. For the other $n$ it has no fixed point.
:::

::: proof
Let $\lambda \in D_n$ with $s \le t$ and not $s = t = r$, and let $\mu$ be the result of move A. Then $s \le r - 1$: this holds if $t < r$, and if $t = r$ it holds because $s \ne r$. So the $s$ rows that get a cell are not the base. The parts of $\mu$ are $\lambda_1 + 1, \dots, \lambda_s + 1, \lambda_{s+1}, \dots, \lambda_{r-1}$. They are distinct, they add up to $n$, and $\mu$ has one part fewer than $\lambda$.

The slope of $\mu$ is $s$. Its first $s$ parts are consecutive since $s \le t$. If $s < r - 1$, the next part is $\lambda_{s+1} \le \lambda_s - 1 = \mu_s - 2$, which ends the run. The base of $\mu$ is at least $\lambda_{r-1} > \lambda_r = s$, so move B applies to $\mu$ unless $\mu$ is the second exception. That would need $s = r - 1$ and a base $r$, but then the base is $\lambda_{r-1} + 1 \ge s + 2 = r + 1$. Move B on $\mu$ takes one cell from each of its $s$ largest parts and adds the part $s$, which gives $\lambda$ back. So $\varphi(\varphi(\lambda)) = \lambda$ in this case. @exr:ptid-franklin-full checks the case of move B in the same way.

Each move changes the number of parts by one, so $\varphi$ reverses the sign off its fixed points. The fixed points are $\varnothing$ and the two exceptions above. For a given $n$ at most one of them exists, because the generalized pentagonal numbers are distinct.
:::

::: proof (Proof of the pentagonal number theorem)
By @eq:ptid-signed-distinct, the coefficient of $q^n$ in $(q; q)_\infty$ is the signed sum of $D_n$. By @prop:ptid-franklin-involution and @thm:invol-signed-sum, it is the signed count of the fixed points of $\varphi$. This is $(-1)^k$ when $n = k(3k - 1)/2$ or $n = k(3k + 1)/2$ with $k \ge 1$, and 1 when $n = 0$. In all cases it is the coefficient of $q^n$ on the right of @eq:ptid-pentagonal.
:::

The function `Franklin` of `examples/D2/partitions` computes the base and the slope and makes one of the two moves. It reports a fixed point with the second result `false`.

```go file=examples/D2/partitions/partitions.go region=franklin
r := len(lam)
if r == 0 {
    return lam, false
}
s := lam[r-1] // the smallest part
t := 1        // the slope: lam[0], ..., lam[t-1] are consecutive
for t < r && lam[t] == lam[t-1]-1 {
    t++
}
mu := slices.Clone(lam)
switch {
case s <= t && !(t == r && s == r):
    mu = mu[:r-1] // remove the smallest part
    for i := 0; i < s; i++ {
        mu[i]++ // and put one cell on each of the s largest parts
    }
case s > t && !(t == r && s == r+1):
    for i := 0; i < t; i++ {
        mu[i]-- // remove the slope
    }
    mu = append(mu, t) // and make it a new smallest part
default:
    return lam, false
}
```

The tests apply `Franklin` to every partition into distinct parts of each $n \le 40$. They check that $\varphi(\varphi(\lambda)) = \lambda$, that the number of parts changes by one off the fixed points, and that the fixed points are the partitions of the proposition. They also compare the signed sums with the coefficients of the product.

Franklin's involution is the model for @thm:invol-signed-sum. A product of factors with signs becomes a signed sum over a set, an involution cancels most terms, and the few fixed points give a sparse formula. The next section turns the formula into a fast way to compute $p(n)$.

::: check chk:ptid-pentagonal
1. List the generalized pentagonal numbers up to 40, with the sign of each in @eq:ptid-pentagonal.
2. Apply $\varphi$ to $9 + 8 + 7 + 2$, and apply $\varphi$ to the result.
3. Which partition of 22 is fixed by $\varphi$, and what is its sign?
:::
