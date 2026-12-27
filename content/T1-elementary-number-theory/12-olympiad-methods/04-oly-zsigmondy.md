---
title: Zsigmondy's theorem
---

The numbers $2^n - 1$ for $n = 1, 2, 3, \dots$ are $1, 3, 7, 15, 31, 63, 127, 255, \dots$, and nearly each of them brings a prime that no earlier one has: 3, 7, 5, 31, then nothing new in $63 = 3^2 \cdot 7$, then 127 and 17.

::: definition def:oly-primitive-divisor (Primitive prime divisor)
Let $a > b \geq 1$ be coprime integers and $n \geq 1$. A prime $p$ is a **primitive prime divisor** of $a^n - b^n$ if $p \mid a^n - b^n$ and $p \nmid a^k - b^k$ for $1 \leq k < n$.
:::

::: lean def:oly-primitive-divisor
:::

For $b = 1$ this says that $a$ has order $n$ modulo $p$. Then $n \mid p - 1$, so $p \equiv 1 \pmod n$ and $p > n$.

::: theorem thm:oly-zsigmondy (Zsigmondy's theorem)
Let $a > b \geq 1$ be coprime integers and $n \geq 2$. Then $a^n - b^n$ has a primitive prime divisor, except in two cases: $n = 2$ with $a + b$ a power of 2, and $a = 2$, $b = 1$, $n = 6$.
:::

Bang proved the case $b = 1$ in 1886 [@bang1886], and Zsigmondy the general case in 1892 [@zsigmondy1892]. The result is often called **Zsigmondy's theorem**. The case $n = 2$ is an exception because $a^2 - b^2 = (a - b)(a + b)$, and when $a + b$ is a power of 2 every prime factor already divides $a - b$. For example $3^2 - 1 = 8$. The case $2^6 - 1$ is the one in the list above. @fig:oly-zsigmondy shows the primitive prime divisors of $2^n - 1$ for $n \leq 24$.

::: figure fig:oly-zsigmondy {fig=t1-oly-zsigmondy width=0.85}
The primitive prime divisors $p$ of $2^n - 1$ for $2 \leq n \leq 24$, plotted as $\log_{10} p$. Every $n$ has at least one except $n = 6$. None lies below the dashed line $p = n + 1$, since $p \equiv 1 \pmod n$. For $n = 11$ they are 23 and 89, and for $n = 23$ they are 47 and 178481.
:::

## A proof for $a \geq 3$

We prove the case $b = 1$ and $a \geq 3$ with the cyclotomic polynomials of @def:cheb-cyclotomic. The primitive prime divisors of $a^n - 1$ divide $\Phi_n(a)$. Indeed $x^n - 1$ is the product of the $\Phi_k(x)$ for the divisors $k$ of $n$. For a proper divisor $k$ the number $\Phi_k(a)$ divides $a^k - 1$, which a primitive prime divisor does not divide. By @prop:cheb-cyclotomic-divisors, a prime factor $q$ of $\Phi_n(a)$ with $q \nmid n$ is primitive. The other prime factors are few.

::: proposition prop:oly-zsigmondy-weak (The prime factors of $\Phi_n(a)$ that are not primitive)
Let $a \geq 2$ and $n \geq 3$, and let $q$ be a prime factor of $\Phi_n(a)$ that is not a primitive prime divisor of $a^n - 1$. Then $q$ is the largest prime factor of $n$, and $q^2 \nmid \Phi_n(a)$. If $a \geq 3$, then $a^n - 1$ has a primitive prime divisor.
:::

::: proof
Let $d$ be the order of $a$ modulo $q$. Then $d \mid n$ and $d < n$, and $q \mid n$ by @prop:cheb-cyclotomic-divisors. Write $n = dm$ with $m > 1$. For a prime factor $r$ of $m$, every divisor of $n/r$ is a proper divisor of $n$, so $\Phi_n(x)(x^{n/r} - 1)$ divides $x^n - 1$. Hence $q$ divides
$$
Q_r = \frac{a^n - 1}{a^{n/r} - 1} .
$$
If $q$ is odd, apply @thm:oly-lte to $A = a^d$ and $1$. It gives $v_q(Q_r) = v_q(m) - v_q(m/r)$, which is 1 if $r = q$ and 0 otherwise. So every prime factor of $m$ is $q$, and $n = d q^j$. Since $d \mid q - 1$, all prime factors of $d$ are smaller than $q$, so $q$ is the largest prime factor of $n$. Also $v_q(\Phi_n(a)) \leq v_q(Q_q) = 1$.

If $q = 2$, then $a$ is odd and $d = 1$. For an odd prime $r$, $Q_r$ is a sum of $r$ odd powers of $a$, hence odd, so $m$ and $n$ are powers of 2. Then $n \geq 4$ and $\Phi_n(a) = a^{n/2} + 1 \equiv 2 \pmod 4$, since $a^{n/2}$ is an odd square.

Now let $a \geq 3$, and let $P$ be the largest prime factor of $n$. If $a^n - 1$ had no primitive prime divisor, then by the first part $\Phi_n(a)$ would divide $P$. But each primitive $n$th root of unity $\zeta \neq 1$ has $|a - \zeta| > a - 1 \geq 2$, so $|\Phi_n(a)| > 2^{\varphi(n)}$. As $P \mid n$, $\varphi(n) \geq P - 1$, and $2^{P-1} \geq P$. So $|\Phi_n(a)| > P$, a contradiction.
:::

For $a = 2$ the bound $|\Phi_n(2)| > 1$ is too weak, and indeed $\Phi_6(2) = 3$ is the largest prime factor of 6. The full proof bounds $\Phi_n(2)$ more closely [@zsigmondy1892].

## Using the theorem

Find all $n \geq 1$ and $k \geq 1$ with $2^n - 1 = 3^k$. The prime 3 divides $2^2 - 1$, so it is primitive only for $n = 2$. For $n \geq 3$ with $n \neq 6$, the number $2^n - 1$ has a primitive prime divisor, which is not 3. For $n = 6$, $63$ is not a power of 3, and $n = 1$ gives $1$. So $n = 2$, $k = 1$ is the only solution.

@alg:oly-zsigmondy finds the primitive prime divisors without factoring $a^n - b^n$ in full.

::: algorithm alg:oly-zsigmondy (Primitive prime divisors)
1. given coprime $a > b \geq 1$ and $n \geq 1$; let $m = a^n - b^n$
2. for each proper divisor $k$ of $n$
3. | while $g = \gcd(m, a^k - b^k) > 1$, replace $m$ by $m/g$
4. return the prime factors of $m$
:::

```go file=examples/T1/olympiad/olympiad.go region=zsigmondy
// Primitive returns the primitive prime divisors of a^n - b^n for
// a > b >= 1 with gcd(a, b) = 1: the primes that divide a^n - b^n and no
// a^k - b^k with 1 <= k < n. It divides out the common factors with
// a^k - b^k for every proper divisor k of n; what is left has only
// primitive prime factors, which it finds with factor.Factor. The part left
// must be below 2^63.
func Primitive(a, b int64, n int) []uint64 {
    m := diff(a, b, n)
    g := new(big.Int)
    for k := 1; k < n; k++ {
        if n%k != 0 {
            continue
        }
        d := diff(a, b, k)
        for g.GCD(nil, nil, m, d).Cmp(big.NewInt(1)) != 0 {
            m.Quo(m, g)
        }
    }
    if !m.IsUint64() || m.Uint64() >= 1<<63 {
        panic("olympiad: primitive part too large")
    }
    ps := factor.Factor(m.Uint64())
    return slices.Compact(ps)
}
```

The test runs it for all coprime $1 \leq b < a \leq 10$ and all $n \geq 2$ with $a^n - b^n < 2^{62}$. It finds the exceptions $2^6 - 1$, $3^2 - 1$, $5^2 - 3^2$, $7^2 - 1$ and $9^2 - 7^2$, all of the two kinds in @thm:oly-zsigmondy.

::: check chk:oly-zsigmondy
1. Find the primitive prime divisors of $2^{10} - 1$ and of $3^4 - 1$.
2. Why is 2 never a primitive prime divisor of $a^n - 1$ for $n \geq 2$?
3. Show that $5^2 - 3^2$ has no primitive prime divisor.
:::
