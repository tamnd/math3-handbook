---
title: Irreducible polynomials
---

A4 proved that $x^{p^n} - x$ is the product of the monic irreducible polynomials over $\mathbb{F}_p$ whose degree divides $n$ (@prop:irrt-frobenius-product), and counted them. With the field $\mathbb{F}_{p^n}$ in hand the product formula takes a few lines. The same idea gives a fast test for irreducibility.

## The factors of x^(p^n) − x

::: theorem thm:ffld-factor-xq (The factorization of x^(p^n) − x)
Let $p$ be a prime and $n \geq 1$. In $\mathbb{F}_p[x]$,
$$ x^{p^n} - x = \prod g , $$
where $g$ runs over the monic irreducible polynomials over $\mathbb{F}_p$ whose degree divides $n$, each taken once.
:::

::: proof
By @prop:ffld-roots-xq, $x^{p^n} - x$ is the product of $x - a$ over $a \in \mathbb{F}_{p^n}$. Group the factors by the minimal polynomial of $a$ over $\mathbb{F}_p$. By @prop:ffld-conjugates each group is a monic irreducible $g$ whose degree divides $n$, and the groups are disjoint. So $x^{p^n} - x$ is a product of distinct such $g$.

Conversely, let $g$ be monic irreducible of degree $d$ dividing $n$. Then $\mathbb{F}_p[x]/(g)$ is a field with $p^d$ elements. The class of $x$ satisfies $x^{p^d} = x$ there, so $g$ divides $x^{p^d} - x$. And $x^{p^d} - x$ divides $x^{p^n} - x$, as in the proof of @thm:ffld-subfields. So $g$ occurs in the product.
:::

::: lean thm:ffld-factor-xq
:::

Comparing degrees gives Gauss's formula $\sum_{d \mid n} d\,N_p(d) = p^n$ of @thm:irrt-count, where $N_p(d)$ is the number of monic irreducible polynomials of degree $d$. Möbius inversion solves it:
$$ N_p(n) = \frac{1}{n} \sum_{d \mid n} \mu(d)\, p^{n/d} . $$
Here $\mu$ is the Möbius function: $\mu(d) = 0$ when $d$ has a square factor other than 1, and $\mu(d) = (-1)^k$ when $d$ is a product of $k$ distinct primes. For $p = 2$ and $n = 10$ the divisors with $\mu(d) \neq 0$ are 1, 2, 5 and 10, so $N_2(10) = (2^{10} - 2^5 - 2^2 + 2)/10 = 99$. For $p = 3$ and $n = 5$, $N_3(5) = (3^5 - 3)/5 = 48$. The main term $p^n/n$ dominates, and @fig:ffld-irreducible-count shows how fast the other terms fade.

::: figure fig:ffld-irreducible-count {fig=a5-ffld-irreducible-count width=0.95}
The number $N_2(n)$ of monic irreducible polynomials of degree $n$ over $\mathbb{F}_2$, for $n = 1, \dots, 20$. Left: $\log_2 N_2(n)$ as dots, against the curve $\log_2(2^n/n)$. Right: the ratio $nN_2(n)/2^n$, which is $1/2$ at $n = 2$ and tends to 1. For example $N_2(10) = 99$ and $N_2(20) = 52377$.
:::

About one monic polynomial of degree $n$ in $n$ is irreducible. So a random search for an irreducible polynomial of degree $n$ needs about $n$ tries, if each try has a fast test.

## Over a larger field

The theorem holds with any finite field in place of $\mathbb{F}_p$, with the same proof. Over $\mathbb{F}_{p^m}$, the polynomial $x^{p^{mk}} - x$ is the product of the monic irreducible polynomials over $\mathbb{F}_{p^m}$ whose degree divides $k$.

::: example ex:ffld-x16-over-f4 (The factors of x^16 − x over the field with four elements)
Over $\mathbb{F}_2$, $x^{16} - x$ has the six factors of @fig:ffld-xq-factor. Over $\mathbb{F}_4$ it is the product of the monic irreducibles of degree 1 and 2 over $\mathbb{F}_4$. There are 4 of degree 1, and $(16 - 4)/2 = 6$ of degree 2, with $4 + 12 = 16$. Each quartic over $\mathbb{F}_2$ splits into two quadratics over $\mathbb{F}_4$. For instance $x^4 + x + 1 = (x^2 + x + \alpha)(x^2 + x + \alpha + 1)$, where $\alpha^2 = \alpha + 1$ in $\mathbb{F}_4$.
:::

## Rabin's test

A polynomial $f$ of degree $n$ is irreducible exactly when it has no factor of degree between 1 and $n/2$. Trial division by all such factors takes exponential time. The theorem gives a better way: the factors of $f$ of degree dividing $k$ are the factors of $\gcd(f, x^{p^k} - x)$. And $x^{p^k}$ modulo $f$ costs $k$ powerings by $p$, each a few multiplications modulo $f$.

::: proposition prop:ffld-rabin (Rabin's test)
Let $f \in \mathbb{F}_p[x]$ be monic of degree $n \geq 1$. Then $f$ is irreducible exactly when

1. $f$ divides $x^{p^n} - x$, and
2. $\gcd(f, x^{p^{n/\ell}} - x) = 1$ for every prime $\ell$ that divides $n$.
:::

::: proof
Let $f$ be irreducible. Condition 1 holds by @thm:ffld-factor-xq. For condition 2, the gcd divides $f$, so it is 1 or $f$. If it were $f$, then $f$ would divide $x^{p^{n/\ell}} - x$, and $n$ would divide $n/\ell$ by the theorem. That is impossible.

Conversely, let conditions 1 and 2 hold. By condition 1 and the theorem, $f$ is a product of distinct irreducibles whose degrees divide $n$. Suppose one of them, $g$, has degree $d < n$. Then $n/d > 1$ has a prime factor $\ell$, and $d$ divides $n/\ell$. So $g$ divides $x^{p^{n/\ell}} - x$ and $f$, against condition 2. So every factor has degree $n$, and $f$ is irreducible.
:::

::: lean prop:ffld-rabin
:::

::: algorithm alg:ffld-rabin (Rabin's test for irreducibility)
1. $h \gets x^{p^n} \bmod f$, by $n$ powerings to the power $p$ modulo $f$
2. if $h \neq x$: return reducible
3. for each prime $\ell$ dividing $n$:
4. | $h \gets x^{p^{n/\ell}} \bmod f$
5. | if $\gcd(f, h - x) \neq 1$: return reducible
6. return irreducible
:::

```go file=examples/A5/gf/gf.go region=rabin
if !frobPow(f, n).Sub(x).Mod(f).IsZero() {
    return false // f does not divide x^(p^n) - x
}
for _, l := range PrimeFactors(n) {
    h := frobPow(f, n/l).Sub(x) // x^(p^(n/l)) - x, modulo f
    if fpoly.GCD(f, h).Deg() > 0 {
        return false // f has a factor of degree dividing n/l
    }
}
return true
```

Both conditions are needed. The polynomial $x^4 + x = x(x + 1)(x^2 + x + 1)$ over $\mathbb{F}_2$ divides $x^{16} - x$, so it passes condition 1, but $\gcd(x^4 + x, x^4 - x) = x^4 + x$. The polynomial $x^4 + 1 = (x + 1)^4$ fails condition 1: modulo $f$, $x^4 = 1$, so $x^{16} = 1 \neq x$.

::: example ex:ffld-rabin-quartic (Rabin's test on a quartic)
Let $f = x^4 + x^3 + x^2 + x + 1$ over $\mathbb{F}_2$, so $n = 4$ and the only prime is $\ell = 2$. Since $x^5 = 1$ modulo $f$, $x^{16} = x$, and condition 1 holds. Next $x^4 = x^3 + x^2 + x + 1$ modulo $f$, so $h - x = x^3 + x^2 + 1$. Euclid's algorithm gives remainders $x^2 + 1$, then $x$, then $1$, so the gcd is 1. Thus $f$ is irreducible.
:::

The package `gf` runs the test on every monic polynomial of degree at most 8 over $\mathbb{F}_2$ and compares it with the test of A4. It finds the 99 irreducibles of degree 10 over $\mathbb{F}_2$ and the 48 of degree 5 over $\mathbb{F}_3$.

::: check chk:ffld-irreducible
1. Compute $N_2(6)$ and $N_3(4)$ by the Möbius formula.
2. Which factors of $x^{64} - x$ over $\mathbb{F}_2$ have degree 3? How many factors of each degree are there?
3. Why does Rabin's test need only the primes $\ell$ dividing $n$, and not every proper divisor of $n$?
:::
