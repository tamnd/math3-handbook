---
title: Primes in progressions
---

Euclid's proof adapts to some progressions. F1 finds infinitely many primes $\equiv 3 \pmod 4$ (@exr:pc-4k3), and @prop:qres-primes-4k1 finds infinitely many $\equiv 1 \pmod 4$. This section finds infinitely many primes $\equiv 1 \pmod n$ for every $n$, with the polynomials whose roots are the roots of unity.

## Cyclotomic polynomials

A complex number $\zeta$ with $\zeta^n = 1$ is an $n$th root of unity. It is primitive if $\zeta^d \neq 1$ for $0 < d < n$. The primitive $n$th roots of unity are the numbers $e^{2\pi i k/n}$ with $1 \leq k \leq n$ and $\gcd(k, n) = 1$, so there are $\varphi(n)$ of them.

::: definition def:cheb-cyclotomic (Cyclotomic polynomial)
For $n \geq 1$, the $n$th **cyclotomic polynomial** is
$$
\Phi_n(x) = \prod_{\zeta} (x - \zeta) ,
$$
where $\zeta$ runs over the primitive $n$th roots of unity.
:::

::: lean def:cheb-cyclotomic
:::

So $\Phi_1(x) = x - 1$, $\Phi_2(x) = x + 1$ and $\Phi_4(x) = x^2 + 1$. For a prime $p$, $\Phi_p(x) = 1 + x + \cdots + x^{p - 1}$, the polynomial of @sec:rcp-gauss-sums. Each $n$th root of unity is a primitive $d$th root of unity for exactly one divisor $d$ of $n$, its order. Grouping the $n$ roots of $x^n - 1$ by their order gives
$$
x^n - 1 = \prod_{d \mid n} \Phi_d(x) ,
$$
the relation that @sec:arf-mobius used to describe $\Phi_n$. It shows by induction on $n$ that $\Phi_n$ has integer coefficients. Indeed $\Phi_n$ is $x^n - 1$ divided by the product of the $\Phi_d$ with $d \mid n$, $d < n$. That product has integer coefficients and leading coefficient 1, and long division by such a polynomial stays in the integers. The Go function divides in this way:

```go file=examples/T1/primes/primes.go region=cyclotomic
// Cyclotomic returns the coefficients c[0], ..., c[phi(n)] of Phi_n(x),
// lowest degree first. It divides x^n - 1 by Phi_d(x) for every proper
// divisor d of n. Each Phi_d is monic with integer coefficients, so the
// long division stays in the integers.
func Cyclotomic(n int) []int64 {
    num := make([]int64, n+1)
    num[0], num[n] = -1, 1
    for d := 1; d < n; d++ {
        if n%d == 0 {
            num = divide(num, Cyclotomic(d))
        }
    }
    return num
}

// divide returns a / b for a monic b that divides a exactly.
func divide(a, b []int64) []int64 {
    r := append([]int64(nil), a...)
    q := make([]int64, len(a)-len(b)+1)
    for i := len(q) - 1; i >= 0; i-- {
        c := r[i+len(b)-1]
        q[i] = c
        for j, bj := range b {
            r[i+j] -= c * bj
        }
    }
    return q
}
```

For example $\Phi_{12}(x) = x^4 - x^2 + 1$. The coefficients of $\Phi_n$ are $0$ and $\pm 1$ for every $n < 105$, but $\Phi_{105}$ has the coefficient $-2$ at $x^7$ and at $x^{41}$. Also $\Phi_n(0) = 1$ for $n \geq 2$, since the constant terms in $x^n - 1 = \prod_{d \mid n} \Phi_d(x)$ multiply to $-1$, and $\Phi_1(0) = -1$.

## Prime divisors of the values

The values of $\Phi_n$ at integers have special prime factors.

::: proposition prop:cheb-cyclotomic-divisors (Prime divisors of cyclotomic values)
Let $n \geq 1$ and $a$ be integers, and let $q$ be a prime with $q \mid \Phi_n(a)$ and $q \nmid n$. Then $a$ has order $n$ modulo $q$, and $q \equiv 1 \pmod n$.
:::

::: proof
All polynomials in this proof have integer coefficients, and we read them modulo $q$. Since $\Phi_n(a)$ divides $a^n - 1$, we have $a^n \equiv 1 \pmod q$ and $q \nmid a$. Let $d$ be the order of $a$ modulo $q$ (@def:ord-order). By @prop:ord-divides, $d \mid n$.

Suppose $d < n$. Then $q$ divides $a^d - 1 = \prod_{e \mid d} \Phi_e(a)$, so $q \mid \Phi_e(a)$ for some $e \mid d$. Now $e$ and $n$ are distinct divisors of $n$, so $\Phi_e(x)\Phi_n(x)$ divides $x^n - 1$. Both factors vanish at $a$ modulo $q$, so each has the factor $x - a$ modulo $q$, and
$$
x^n - 1 \equiv (x - a)^2 g(x) \pmod q
$$
for a polynomial $g$. Take derivatives: $n x^{n - 1} \equiv (x - a)\bigl(2g(x) + (x - a)g'(x)\bigr)$. At $x = a$ this gives $n a^{n - 1} \equiv 0 \pmod q$. But $q \nmid n$ and $q \nmid a$, a contradiction.

So $d = n$. By Fermat's little theorem $a^{q - 1} \equiv 1$, so $n \mid q - 1$.
:::

::: lean prop:cheb-cyclotomic-divisors
:::

For example $\Phi_{12}(2) = 13$ and $\Phi_{12}(10) = 9901$, and both are prime and $\equiv 1 \pmod{12}$.

::: theorem thm:cheb-primes-one-mod-n (Primes congruent to 1)
For every $n \geq 1$ there are infinitely many primes $p \equiv 1 \pmod n$.
:::

::: proof
Let $p_1, \dots, p_r$ be any finite list of primes $\equiv 1 \pmod n$, possibly empty. We find one more. Let $P = n p_1 \cdots p_r$. For every integer $k$, $\Phi_n(kP) \equiv \Phi_n(0) = \pm 1 \pmod P$. Since $\Phi_n$ has leading coefficient 1 and degree $\varphi(n) \geq 1$, $|\Phi_n(kP)| > 1$ for some $k$. Let $q$ be a prime factor of $\Phi_n(kP)$. Then $q \nmid P$, so $q \nmid n$ and $q$ is not on the list. By @prop:cheb-cyclotomic-divisors, $q \equiv 1 \pmod n$.
:::

::: lean thm:cheb-primes-one-mod-n
:::

With $n = 8 q_1 \cdots q_r$ this supplies the primes that @sec:qres-sums needed.

## Dirichlet's theorem

For other classes the elementary methods give only special cases. The general theorem needs analysis.

::: theorem thm:cheb-dirichlet (Dirichlet's theorem)
Let $n \geq 1$ and $a$ be integers with $\gcd(a, n) = 1$. Then there are infinitely many primes $p \equiv a \pmod n$.
:::

::: lean thm:cheb-dirichlet
:::

This is **Dirichlet's theorem** on primes in progressions, proved in 1837 with the characters of the group $(\mathbb{Z}/n\mathbb{Z})^\times$ and the series $\sum \chi(m) m^{-s}$ [@dirichlet1837]. We do not prove it here. T3 proves it. De la Vallée Poussin proved in 1896 the stronger statement that the $\varphi(n)$ classes share the primes equally: the number of primes $p \leq x$ with $p \equiv a \pmod n$, divided by $\pi(x)$, tends to $1/\varphi(n)$ [@vallee1896]. @fig:cheb-progressions shows the four classes modulo 10 below 1000.

::: figure fig:cheb-progressions {fig=t1-cheb-progressions width=0.7}
The primes below 1000 in the four classes $1$, $3$, $7$ and $9$ modulo 10. The counts are 40, 42, 46 and 38, close to their average $41.5$ (dashed line). The primes 2 and 5 lie in no class.
:::

The classes 3 and 7, which are not squares modulo 10, are slightly ahead. Chebyshev noticed in 1853 that primes $\equiv 3 \pmod 4$ lead the primes $\equiv 1 \pmod 4$ in the same way for most $x$. This bias does not contradict the theorem, since the lead is small compared with the counts.

A progression in the other sense is a list of primes with constant differences, such as $5, 11, 17, 23, 29$. In 2004 Green and Tao proved that the primes contain such lists of every finite length [@greentao2008].

::: check chk:cheb-progressions
1. Compute $\Phi_3$, $\Phi_6$ and $\Phi_8$, and check that their degrees are $\varphi(3)$, $\varphi(6)$ and $\varphi(8)$.
2. Factor $\Phi_6(2) = 3$ and $\Phi_6(5) = 21$. Which prime factor is not $\equiv 1 \pmod 6$, and why is this allowed?
3. Run the proof of @thm:cheb-primes-one-mod-n with $n = 4$ and the empty list. Which prime does $k = 1$ give?
:::
