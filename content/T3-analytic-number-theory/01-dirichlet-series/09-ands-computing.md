---
title: Computing averages
---

The tables of this chapter need $\mu$, $\Lambda$ and $\tau$ for all $n$ up to $10^6$. The [[sieve-of-eratosthenes|sieve of Eratosthenes]] takes a prime $p$ and visits its multiples. A table of the whole range needs memory of the size $x$, so we cut the range into blocks and treat one block at a time.

## A sieve in blocks

Take the block from 100 to 106. The primes up to $\sqrt{106}$ are 2, 3, 5 and 7. We divide each number by these primes as often as possible and note the exponents. What is left is 1 or a prime, because two primes above $\sqrt{106}$ have a product above 106.

| $n$ | 100 | 101 | 102 | 103 | 104 | 105 | 106 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| rest | 1 | 101 | 17 | 103 | 13 | 1 | 53 |
| $\tau(n)$ | 9 | 2 | 8 | 2 | 8 | 8 | 4 |
| $\mu(n)$ | 0 | $-1$ | $-1$ | $-1$ | 0 | $-1$ | 1 |

::: algorithm alg:ands-segmented-sieve (Sieve for arithmetic functions in a block)
**Input:** a block $[u, v]$ and the primes up to $\sqrt v$.

1. set $\operatorname{rest}(n) = n$, $\mu(n) = 1$, $\tau(n) = 1$ for $u \le n \le v$
2. for each prime $p \le \sqrt v$ and each multiple $n$ of $p$ in the block
   | divide $\operatorname{rest}(n)$ by $p$ as often as possible, $e$ times
   | multiply $\tau(n)$ by $e + 1$, and $\mu(n)$ by $-1$ if $e = 1$ and by 0 if $e \ge 2$
3. for each $n$ with $q = \operatorname{rest}(n) > 1$, use the factor $q^1$ in the same way

**Output:** the values of $\mu$ and $\tau$ on the block. The program counts the primes of $n$ too. If there is one prime $p$, then $\Lambda(n) = \log p$, otherwise $\Lambda(n) = 0$.
:::

```go file=examples/T3/arith/sieve.go region=block
// SieveBlock returns the block of lo..hi, for 1 <= lo <= hi. The list primes
// must contain every prime up to the square root of hi, in increasing order.
func SieveBlock(lo, hi int, primes []int) *Block {
    b := newBlock(lo, hi)
    rest := make([]int, hi-lo+1) // the part of n that is not factored yet
    for i := range rest {
        rest[i] = lo + i
    }
    for _, p := range primes {
        if p*p > hi {
            break
        }
        for n := (lo + p - 1) / p * p; n <= hi; n += p {
            i, e := n-lo, 0
            for rest[i]%p == 0 {
                rest[i], e = rest[i]/p, e+1
            }
            b.multiply(i, p, e)
        }
    }
    for i, q := range rest {
        if q > 1 { // one prime factor above the square root of hi
            b.multiply(i, q, 1)
        }
    }
    return b
}
```

For a block of length $L$ the visits of step 2 are at most $\sum_{p \le \sqrt v} (\frac Lp + 1)$. By @thm:ands-mertens this is $L \log \log v + O(L + \sqrt v)$. With $L$ about $\sqrt x$ the work for all blocks is $O(x \log \log x)$, and the memory is $O(\sqrt x)$.

With this program we have $M(10^6) = 212$, where $M(x) = \sum_{n \le x} \mu(n)$. If the signs of $\mu(n)$ came from a coin, we would expect a sum of the size $\sqrt{607\,926} = 780$. How small $M(x)$ is in general is one form of the Riemann hypothesis (Chapter 12).

## The constant of Mertens

The formula @eq:ands-mertens-constant is exact, but its series is slow. The primes up to $10^6$ leave an error of about $4 \cdot 10^{-8}$. We can do much better with values of $\zeta$ at integers.

::: proposition prop:ands-mertens-series (A fast series for B)
$$ B = \gamma + \sum_{k = 2}^\infty \frac{\mu(k)}{k} \log \zeta(k) . $$ {#eq:ands-mertens-series}
More generally let $y \ge 1$ and $\zeta_y(k) = \zeta(k) \prod_{p \le y} (1 - p^{-k})$. Then
$$ B = \gamma + \sum_{p \le y} \Big( \log \Big( 1 - \frac1p \Big) + \frac1p \Big) + \sum_{k = 2}^\infty \frac{\mu(k)}{k} \log \zeta_y(k) . $$ {#eq:ands-mertens-series-y}
:::

::: proof
The first formula is the case $y = 1$ of the second. Let $S(k) = \sum_{p > y} p^{-k}$ for $k \ge 2$. The Euler product of $\zeta_y(k)$ has only the primes $p > y$, so $\log \zeta_y(k) = \sum_{m \ge 1} \frac{S(mk)}{m}$, as in @eq:ands-log-zeta. Then
$$ \sum_{k = 2}^\infty \frac{\mu(k)}{k} \log \zeta_y(k) = \sum_{k = 2}^\infty \sum_{m = 1}^\infty \frac{\mu(k)}{mk}\, S(mk) = \sum_{n = 2}^\infty \frac{S(n)}{n} \sum_{k \mid n,\ k \ge 2} \mu(k) = -\sum_{n = 2}^\infty \frac{S(n)}{n} . $$
The last step holds because the sum of $\mu(k)$ over all divisors of $n \ge 2$ is 0, and the divisor $k = 1$ gives 1. We may change the order because the double sum converges absolutely: $S(n) \le \zeta(n) - 1 \le 3 \cdot 2^{-n}$, and $n$ has at most $n$ divisors. On the other side
$$ \sum_{p > y} \Big( \log \Big( 1 - \frac1p \Big) + \frac1p \Big) = -\sum_{p > y} \sum_{n \ge 2} \frac{1}{n p^n} = -\sum_{n = 2}^\infty \frac{S(n)}{n} , $$
and all terms of this double sum have one sign. So the sums are equal, and @eq:ands-mertens-constant gives the claim.
:::

Here $\zeta(n) - 1 \le 2^{-n} + \int_2^\infty t^{-n}\, dt = 2^{-n} \big( 1 + \frac{2}{n - 1} \big)$. With $y = 1$ the first terms are
$$ 0.577216 - 0.248850 - 0.061345 - 0.007252 + 0.002866 - 0.001188 = 0.261446 , $$
for $k = 2, 3, 5, 6, 7$. The error is about $5 \cdot 10^{-5}$. The terms fall like $2^{-k}$. With the primes 2, 3, 5 and 7 taken out they fall like $11^{-k}$.

::: algorithm alg:ands-mertens-constant (The constant of Mertens)
**Input:** a bound $y$ for the primes, a last index $K$ and a number of terms $n$.

1. set $b = \sum_{m \le n} \frac1m - \log(n + \frac12)$, a value for $\gamma$
2. for each prime $p \le y$ add $\log(1 - \frac1p) + \frac1p$ to $b$
3. for $k = 2, \dots, K$ with $\mu(k) \ne 0$
   | compute $z = \big( \sum_{m \le n} m^{-k} + \int_{n + 1/2}^\infty t^{-k}\, dt \big) \prod_{p \le y} (1 - p^{-k})$
   | add $\frac{\mu(k)}{k} \log z$ to $b$

**Output:** $b$, a value for $B$.
:::

In step 1 the function $\frac1t$ is convex, so $\frac1m < \int_{m - 1/2}^{m + 1/2} \frac{dt}{t}$ and the value is above $\gamma$. The difference is at most $\frac{1}{24 n^2}$. For $n = 10^5$, $y = 10$ and $K = 10$ the error of the program is $4.5 \cdot 10^{-12}$, and nearly all of it comes from step 1. So $B = 0.2614972128\ldots$

::: check chk:ands-computing
1. Use the block sieve by hand for $n = 120, 121, 122$. Which primes do you need?
2. Why does the program divide $\operatorname{rest}(n)$ and not only note that $p$ divides $n$?
3. How many terms $k$ do you need in @eq:ands-mertens-series-y with $y = 1000$ for an error below $10^{-12}$, if $\gamma$ is exact?
:::
