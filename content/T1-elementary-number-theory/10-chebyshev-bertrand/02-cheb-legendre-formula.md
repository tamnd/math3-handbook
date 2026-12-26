---
title: Legendre's formula
---

The bounds of this chapter come from the prime factorizations of $n!$ and of binomial coefficients. We need a name for the exponent of a prime.

::: definition def:cheb-valuation (The p-adic valuation)
Let $p$ be a prime and $n$ a nonzero integer. The **$p$-adic valuation** $v_p(n)$ is the largest integer $k \geq 0$ with $p^k \mid n$.
:::

::: lean def:cheb-valuation
:::

So $v_2(24) = 3$ and $v_3(24) = 1$, and $v_p(n) = 0$ when $p \nmid n$. By the fundamental theorem of arithmetic (@thm:fundamental-theorem-arithmetic), $n = \pm \prod_p p^{v_p(n)}$, and $v_p(mn) = v_p(m) + v_p(n)$. Also $m \mid n$ if and only if $v_p(m) \leq v_p(n)$ for every prime $p$.

## The exponent of a prime in a factorial

How many factors 2 does $30!$ contain? The numbers up to 30 include 15 multiples of 2, and each gives one factor. Of these, 7 are multiples of 4 and give a second factor, 3 are multiples of 8 and give a third, and 1 is a multiple of 16 and gives a fourth. So $v_2(30!) = 15 + 7 + 3 + 1 = 26$. @fig:cheb-legendre-formula shows the count.

::: figure fig:cheb-legendre-formula {fig=t1-cheb-legendre-formula width=0.85}
Each number $m \leq 30$ carries a stack of $v_2(m)$ squares. The rows hold $15$, $7$, $3$ and $1$ squares, the numbers of multiples of $2$, $4$, $8$ and $16$, so $v_2(30!) = 26$.
:::

For a prime $p$ and an integer $n \geq 0$, let $s_p(n)$ be the sum of the digits of $n$ in base $p$ (@prop:base-representation-unique). For example $30 = 11110_2$, so $s_2(30) = 4$.

::: theorem thm:cheb-legendre-formula (Legendre's formula)
Let $p$ be a prime and $n \geq 1$. Then
$$
v_p(n!) = \sum_{k \geq 1} \left\lfloor \frac{n}{p^k} \right\rfloor = \frac{n - s_p(n)}{p - 1} .
$$
:::

::: proof
Count the pairs $(m, k)$ with $1 \leq m \leq n$, $k \geq 1$ and $p^k \mid m$. For fixed $m$ there are $v_p(m)$ of them, so the number of pairs is $\sum_{m \leq n} v_p(m) = v_p(n!)$. For fixed $k$ there are $\lfloor n/p^k \rfloor$ of them, one for each multiple of $p^k$ up to $n$. This proves the first equality. The sum is finite, since its terms vanish for $p^k > n$.

For the second, write $n = \sum_{i=0}^{r} a_i p^i$ with digits $0 \leq a_i < p$. Then $\lfloor n/p^k \rfloor = \sum_{i \geq k} a_i p^{i - k}$, since the digits below position $k$ add up to less than $p^k$. Summing over $k \geq 1$,
$$
\sum_{k \geq 1} \left\lfloor \frac{n}{p^k} \right\rfloor = \sum_{i=1}^{r} a_i (p^{i-1} + \cdots + p + 1) = \sum_{i=0}^{r} a_i \frac{p^i - 1}{p - 1} = \frac{n - s_p(n)}{p - 1} .
$$
:::

::: lean thm:cheb-legendre-formula
:::

The theorem is the **Legendre formula**, from the second edition of his Essai [@legendre1808]. Check: $(30 - 4)/(2 - 1) = 26$. A number ends in as many zeros as the smaller of $v_2$ and $v_5$. Since $v_5(100!) = 20 + 4 = 24$, the number $100!$ ends in 24 zeros. The second form gives the bound $v_p(n!) < n/(p - 1)$. The Go function computes the second form:

```go file=examples/T1/primes/primes.go region=legendre
// FactorialExponent returns v_p(n!), the exponent of the prime p in n!, by
// Legendre's formula in the form (n - s_p(n)) / (p - 1), where s_p(n) is the
// sum of the digits of n in base p.
func FactorialExponent(n, p int) int {
    s := 0
    for m := n; m > 0; m /= p {
        s += m % p
    }
    return (n - s) / (p - 1)
}
```

## Kummer's theorem

The exponent of $p$ in a binomial coefficient follows by subtraction. Since $\binom{m + n}{m} = (m + n)!/(m!\, n!)$, Legendre's formula gives
$$
v_p \binom{m + n}{m} = \frac{s_p(m) + s_p(n) - s_p(m + n)}{p - 1} .
$$
Add $m$ and $n$ in base $p$ in the school way. A digit sum of at least $p$ in some position leaves that sum minus $p$ and carries 1 into the next position. So each carry lowers the total digit sum by $p - 1$. This proves the next statement.

::: proposition prop:cheb-kummer (Kummer's theorem)
Let $p$ be a prime and $m, n \geq 0$. Then $v_p \binom{m + n}{m}$ is the number of carries in the addition of $m$ and $n$ in base $p$.
:::

::: lean prop:cheb-kummer
:::

This is **Kummer's theorem**, from his paper of 1852 on the reciprocity laws [@kummer1852]. For example $\binom{30}{10}$: in base 2, $10 = 01010_2$ and $20 = 10100_2$ add with no carry, so $\binom{30}{10}$ is odd. On the other hand $10 + 10 = 20$ in base 3 is $101_3 + 101_3 = 202_3$, with no carry, so $3 \nmid \binom{20}{10}$.

A binomial coefficient $\binom{n}{k}$ is odd when $k$ and $n - k$ add with no carry in base 2. This happens when each binary digit 1 of $k$ sits where $n$ has a 1. @fig:cheb-kummer shows the result: Pascal's triangle modulo 2 is a triangle of triangles.

::: figure fig:cheb-kummer {fig=t1-cheb-kummer width=0.7}
The rows $n = 0, \dots, 31$ of Pascal's triangle, with the odd entries filled. By Kummer's theorem, $\binom{n}{k}$ is odd exactly when the binary digits of $k$ are among those of $n$.
:::

::: check chk:cheb-legendre-formula
1. Compute $v_3(100!)$ by both forms of Legendre's formula.
2. In how many zeros does $1000!$ end?
3. Use Kummer's theorem to find $v_2\binom{32}{16}$ and $v_3\binom{18}{9}$.
:::
