---
title: Counting points
---

In this chapter $q = p^k$ is a power of a prime $p$, and $E$ is an elliptic curve over $\mathbb{F}_q$ (@def:glaw-elliptic-curve). The group $E(\mathbb{F}_q)$ is finite. Each $x \in \mathbb{F}_q$ gives at most two points, so $\#E(\mathbb{F}_q) \le 2q + 1$. This section counts the points over a prime field.

## The count by the Legendre symbol

For an odd prime $p$ and an integer $a$, write $\left(\frac{a}{p}\right)$ for the Legendre symbol (@def:qres-legendre). It is $0$ when $p \mid a$, and otherwise $1$ or $-1$ as $a$ is or is not a square modulo $p$. A nonzero square $a$ has exactly two square roots.

::: proposition prop:ecff-legendre-count (The count by the Legendre symbol)
Let $p$ be an odd prime and $E$ an elliptic curve over $\mathbb{F}_p$ with the equation $[a_1, a_2, a_3, a_4, a_6]$. Put $f(x) = 4x^3 + b_2x^2 + 2b_4x + b_6$, with $b_2, b_4, b_6$ as in @def:glaw-discriminant. Then
$$ \#E(\mathbb{F}_p) = p + 1 + \sum_{x \in \mathbb{F}_p} \left(\frac{f(x)}{p}\right) . $$ {#eq:ecff-legendre-count}
For $y^2 = x^3 + ax + b$ the sum is that of $\left(\frac{x^3 + ax + b}{p}\right)$.
:::

::: proof
Multiply the equation by 4 and complete the square on the left. With $b_2 = a_1^2 + 4a_2$, $b_4 = 2a_4 + a_1a_3$ and $b_6 = a_3^2 + 4a_6$ from @def:glaw-discriminant, the equation becomes
$$ (2y + a_1x + a_3)^2 = 4x^3 + b_2x^2 + 2b_4x + b_6 = f(x) . $$
Since 2 is invertible, $y \mapsto 2y + a_1x + a_3$ is a bijection of $\mathbb{F}_p$ for each fixed $x$. So the affine points with first coordinate $x$ are as many as the solutions $Y$ of $Y^2 = f(x)$. There are two when $f(x)$ is a nonzero square, one when $f(x) = 0$ and none otherwise. In each case the number is $1 + \left(\frac{f(x)}{p}\right)$. Summing over the $p$ values of $x$ and adding $O$ gives @eq:ecff-legendre-count. For $y^2 = x^3 + ax + b$ we have $f = 4(x^3 + ax + b)$, and $\left(\frac{4}{p}\right) = 1$ (@prop:qres-multiplicative).
:::

For $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$ the values of $x^3 + x + 1$ at $x = 0, 1, 2, 3, 4$ are $1, 3, 1, 1, 4$, as in @ex:glaw-f5-points. The squares modulo 5 are $1$ and $4$, so the symbols are $1, -1, 1, 1, 1$. The sum is 3, and $\#E(\mathbb{F}_5) = 6 + 3 = 9$.

The symbol $\left(\frac{f(x)}{p}\right)$ behaves roughly like a random sign. So the sum should be small compared with $p$, and $\#E(\mathbb{F}_p)$ should be close to $p + 1$. The rest of the chapter measures the error.

For an elliptic curve $E$ over $\mathbb{F}_q$ the error is $a = q + 1 - \#E(\mathbb{F}_q)$. For a curve with integer coefficients and a prime $p$ of good reduction (@def:tors-good-reduction), we write $a_p = p + 1 - \#\tilde{E}(\mathbb{F}_p)$. By @eq:ecff-legendre-count, $a_p = -\sum_x \left(\frac{f(x)}{p}\right)$ for odd $p$. @sec:ecff-frobenius gives $a$ its proper name, the trace of Frobenius.

## Two tables

Take $y^2 = x^3 - x$ and $y^2 = x^3 + 1$. Their discriminants are $64$ and $-432$, so the first is an elliptic curve over $\mathbb{F}_p$ for $p$ odd, and the second for $p \ge 5$. The table lists $\#E(\mathbb{F}_p)$ and $a_p$ for $p \le 23$.

| $p$ | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| $\#E(\mathbb{F}_p)$ for $x^3 - x$ | 4 | 8 | 8 | 12 | 8 | 16 | 20 | 24 |
| $a_p$ for $x^3 - x$ | 0 | $-2$ | 0 | 0 | 6 | 2 | 0 | 0 |
| $\#E(\mathbb{F}_p)$ for $x^3 + 1$ | | 6 | 12 | 12 | 12 | 18 | 12 | 24 |
| $a_p$ for $x^3 + 1$ | | 0 | $-4$ | 0 | 2 | 0 | 8 | 0 |

Two patterns stand out. For $y^2 = x^3 - x$ the count is $p + 1$ at $p = 3, 7, 11, 19, 23$, the primes with $p \equiv 3 \pmod 4$. For $y^2 = x^3 + 1$ it is $p + 1$ at $p = 5, 11, 17, 23$, the primes with $p \equiv 2 \pmod 3$. @sec:ecff-supersingular proves both patterns. At the other primes the error is never large: $|a_p| \le 8$ while $p \le 23$. Hasse's bound $|a_p| \le 2\sqrt{p}$ allows $|a_{19}| \le 8.7$, and $a_{19} = 8$ comes close.

The values also give the counts of reduced curves over $\mathbb{Q}$. For $y^2 = x^3 + 1$, @ex:tors-x3-plus-1-reduction found 6 points at $p = 5$ and 12 at $p = 7$, as in the table.

## The algorithm

::: algorithm alg:ecff-count (Points by the Legendre symbol)
Input: an odd prime $p$ and integers $a_1, a_2, a_3, a_4, a_6$.
1. compute $b_2$, $b_4$, $b_6$ and the coefficients of $f(x) = 4x^3 + b_2x^2 + 2b_4x + b_6$ modulo $p$
2. $n \gets p + 1$
3. for $x = 0, 1, \dots, p - 1$:
4. | $n \gets n + \left(\frac{f(x)}{p}\right)$, by Euler's criterion
5. return $n$
:::

Each symbol costs one power modulo $p$ by @thm:qres-euler-criterion, so the algorithm takes $O(p \log p)$ multiplications. That is fine for $p$ up to about $10^7$. @sec:ecff-structure finds the order of a point much faster, and René Schoof found in 1985 an algorithm whose time is polynomial in $\log p$, which we do not treat.

```go file=examples/T4/ecfp/count.go region=count
// Count is #E(F_p) for a prime p. For odd p, completing the square gives
// (2y + a1 x + a3)^2 = 4x^3 + b2 x^2 + 2 b4 x + b6, so each x adds
// 1 + (f(x)/p) points and #E(F_p) = p + 1 + sum of (f(x)/p). For p = 2 it
// tries the four pairs (x, y).
func (c Curve) Count(p int64) int64 {
    if p == 2 {
        return c.countSmall(p)
    }
    c2, c1, c0 := c.cubic(p)
    n := p + 1
    for x := range p {
        f := mod(((4*x+c2)*x%p+c1)*x+c0, p) // Horner: 4x^3 + c2 x^2 + c1 x + c0
        n += int64(qres.Legendre(uint64(f), uint64(p)))
    }
    return n
}
```

For many primes at once, `Traces` replaces the symbol by a table of the squares modulo $p$. The curve $y^2 + y = x^3 - x$, which Chapter 12 calls the curve of conductor 37, has $a_2 = -2$, $a_3 = -3$, $a_5 = -2$, $a_7 = -1$ and $a_{11} = -5$. Its discriminant is 37, so 37 is the one bad prime. @fig:ecff-counts plots $a_p/(2\sqrt{p})$ for the good primes below $10^4$. Every value lies in $[-1, 1]$, which is Hasse's bound.

::: figure fig:ecff-counts {fig=t4-ecff-counts width=0.9}
The ratio $a_p/(2\sqrt{p})$ for $y^2 + y = x^3 - x$, one dot for each of the 1228 primes $p < 10^4$ other than 37. All the dots lie between the lines at $-1$ and $1$.
:::

::: check chk:ecff-counting
1. Count the points of $y^2 = x^3 + 2$ over $\mathbb{F}_5$ by @eq:ecff-legendre-count.
2. Why does the proof of @prop:ecff-legendre-count fail for $p = 2$?
3. Find $a_5$ for $y^2 = x^3 - x$ from the table, and check it against the bound $2\sqrt{5}$.
:::
