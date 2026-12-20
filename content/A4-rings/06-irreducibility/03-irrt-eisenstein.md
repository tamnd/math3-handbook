---
title: Eisenstein's criterion
---

The test of the last section needs an irreducible reduction. Eisenstein's criterion works with the opposite situation: the reduction modulo $p$ is as reducible as possible, a constant times $x^n$. One more condition on the constant term then forbids a factorization over $\mathbb{Z}$.

## The criterion

::: definition def:irrt-eisenstein (Eisenstein polynomial)
Let $f = a_n x^n + \dots + a_1 x + a_0$ in $\mathbb{Z}[x]$ have degree $n \geq 1$, and let $p$ be a prime. Then $f$ is an **Eisenstein polynomial** at $p$ when

1. $p$ divides $a_0, a_1, \dots, a_{n-1}$;
2. $p$ does not divide $a_n$;
3. $p^2$ does not divide $a_0$.
:::

::: lean def:irrt-eisenstein
:::

For example, $x^3 + 6x^2 - 9x + 3$ is an Eisenstein polynomial at 3, and $2x^5 - 10x + 15$ is one at 5. The polynomial $x^2 + 2x + 4$ is not one at 2, since $4$ is divisible by $2^2$.

::: theorem thm:irrt-eisenstein (Eisenstein's criterion)
An Eisenstein polynomial $f$ at a prime $p$ is irreducible in $\mathbb{Q}[x]$. If $f$ is also primitive, then it is irreducible in $\mathbb{Z}[x]$.
:::

The statement is **Eisenstein's criterion**. The proof reduces modulo $p$ and uses unique factorization in $\mathbb{F}_p[x]$.

::: proof
Let $c$ be the content of $f$ and $f_0 = f/c$, a primitive polynomial. The prime $p$ does not divide $c$, since $c$ divides $a_n$. So $f_0$ is also an Eisenstein polynomial at $p$. Indeed, $p \mid a_i$ and $p \nmid c$ give $p \mid a_i / c$ for $i < n$, the prime $p$ does not divide $a_n / c$, and $p^2 \mid a_0/c$ would give $p^2 \mid a_0$.

Suppose that $f$, and so $f_0$, factors in $\mathbb{Q}[x]$ into factors of degrees $m \geq 1$ and $k \geq 1$. By @prop:pring-irreducible-over-fraction-field, $f_0 = gh$ in $\mathbb{Z}[x]$ with $\deg g = m$ and $\deg h = k$. Reduce modulo $p$. All coefficients of $f_0$ except the leading one vanish, so
$$ \overline{g} \, \overline{h} = \overline{f_0} = \overline{b} \, x^n , $$
where $b \neq 0$ in $\mathbb{F}_p$ is the class of the leading coefficient of $f_0$. The polynomial $x$ is irreducible, so by unique factorization the monic factors of $\overline{g}$ and $\overline{h}$ are powers of $x$. The degrees of $\overline{g}$ and $\overline{h}$ are at most $m$ and $k$, and they add up to $n = m + k$. So $\overline{g} = u x^m$ and $\overline{h} = v x^k$ with constants $u$ and $v$.

Since $m \geq 1$ and $k \geq 1$, the constant terms of $\overline{g}$ and $\overline{h}$ are $0$. So $p$ divides the constant terms $g(0)$ and $h(0)$, and $p^2$ divides their product $g(0) h(0) = a_0 / c$. This contradicts the third condition. So $f$ is irreducible in $\mathbb{Q}[x]$.

If $f$ is primitive, then a factorization in $\mathbb{Z}[x]$ into nonunits has no constant factor except $\pm 1$, as in the proof of @thm:irrt-mod-p. So it would have two factors of degree at least 1, which we have excluded.
:::

::: lean thm:irrt-eisenstein
:::

The proof uses the third condition only at the end, and the condition is needed. The polynomial $x^2 - 4 = (x - 2)(x + 2)$ satisfies the first two conditions at the prime 2. Its factors reduce to $x$ and $x$, and $2^2$ divides $-4$.

## Two consequences

::: corollary cor:irrt-x-n-minus-p (The polynomials $x^n - p$)
For every $n \geq 1$ and every prime $p$, the polynomial $x^n - p$ is irreducible over $\mathbb{Q}$.
:::

::: proof
The polynomial is an Eisenstein polynomial at $p$: the prime $p$ divides all coefficients below the top, the top coefficient is 1, and $p^2 \nmid -p$.
:::

::: lean cor:irrt-x-n-minus-p
:::

So $\mathbb{Q}[x]$ has irreducible polynomials of every degree. Over $\mathbb{C}$ only degree 1 occurs, by the fundamental theorem of algebra, and over $\mathbb{R}$ only degrees 1 and 2. The corollary also shows that $\sqrt[n]{p}$ is irrational for $n \geq 2$. A rational root of $x^n - p$ would give a factor of degree 1. The same proof works for $x^n - m$ when some prime $p$ divides $m$ and $p^2$ does not.

The criterion has a picture. Mark the point $(i, v_i)$ for each nonzero coefficient $a_i$, where $v_i$ is the exponent of $p$ in $a_i$. For an Eisenstein polynomial the point $(n, 0)$ is on the bottom row, the point $(0, 1)$ is on the second row, and all other points are at height at least 1 (@fig:irrt-eisenstein-newton). The segment from $(0, 1)$ to $(n, 0)$ has slope $-1/n$ and passes through no other point with integer coordinates. This drawing is the Newton polygon of $f$ at $p$. Its segments describe the factors of $f$ over the field of $p$-adic numbers, and one segment with no inner lattice point means one factor.

::: figure fig:irrt-eisenstein-newton {fig=a4-irrt-eisenstein-newton width=0.9}
The exponents of $p = 3$ in the coefficients of $f = x^5 + 9x^4 + 3x^3 + 18x^2 + 27x + 6$. The point over $i$ is at height $v_i$, the exponent of $3$ in $a_i$. Left: all points lie on or above the segment from $(0, 1)$ to $(5, 0)$, the lower boundary of their convex hull. Right: the polynomial $x^4 - 9 = (x^2 - 3)(x^2 + 3)$. Its segment from $(0, 2)$ to $(4, 0)$ passes through the lattice point $(2, 1)$, Eisenstein's criterion does not apply, and the polynomial factors.
:::

## Shifting the variable

Many polynomials are not Eisenstein polynomials at any prime, but become one after a change of variable.

::: proposition prop:irrt-shift (Shifts keep irreducibility)
Let $R$ be a domain, $f \in R[x]$ and $a \in R$. Then $f(x)$ is irreducible in $R[x]$ exactly when $f(x + a)$ is irreducible in $R[x]$.
:::

::: proof
The map $\sigma : R[x] \to R[x]$ with $\sigma(g)(x) = g(x + a)$ is a ring homomorphism, since substitution respects sums and products. The map $\tau$ with $\tau(g)(x) = g(x - a)$ is a homomorphism too, and $\sigma$ and $\tau$ are inverse to each other. So $\sigma$ is an isomorphism of rings. An isomorphism maps units to units and products to products. So it maps irreducible elements to irreducible elements, and so does its inverse.
:::

::: lean prop:irrt-shift
:::

The main example is the polynomial $\Phi_p(x) = x^{p - 1} + x^{p - 2} + \dots + x + 1 = (x^p - 1)/(x - 1)$ for a prime $p$. Its roots are the $p$th roots of unity other than $1$.

::: proposition prop:irrt-cyclotomic-prime (The polynomial $\Phi_p$)
For every prime $p$ the polynomial $\Phi_p(x) = x^{p-1} + \dots + x + 1$ is irreducible over $\mathbb{Q}$.
:::

::: proof
By @prop:irrt-shift it suffices to show that $\Phi_p(x + 1)$ is irreducible. From $(x - 1)\Phi_p(x) = x^p - 1$ we get $x \, \Phi_p(x + 1) = (x + 1)^p - 1$. The binomial theorem gives
$$ \Phi_p(x + 1) = \frac{(x + 1)^p - 1}{x} = \sum_{k=1}^{p} \binom{p}{k} x^{k - 1} = x^{p-1} + \binom{p}{p-1} x^{p-2} + \dots + \binom{p}{2} x + p . $$
The leading coefficient is 1. Every other coefficient $\binom{p}{k}$ with $1 \leq k \leq p - 1$ is divisible by $p$ (@lem:idom-binomial-mod-p), and the constant term $p$ is not divisible by $p^2$. So $\Phi_p(x + 1)$ is an Eisenstein polynomial at $p$, and it is irreducible. @fig:irrt-shift shows the case $p = 5$.
:::

::: lean prop:irrt-cyclotomic-prime
:::

::: figure fig:irrt-shift {fig=a4-irrt-shift width=0.9}
The coefficients of $\Phi_5(x) = x^4 + x^3 + x^2 + x + 1$ and of $\Phi_5(x + 1) = x^4 + 5x^3 + 10x^2 + 10x + 5$, as columns over the exponents $0$ to $4$. Left: before the shift, every coefficient is $1$, and no prime divides them. Right: after the shift, the coefficients are the binomial coefficients $\binom{5}{k}$. All but the leading one are divisible by $5$, and the constant term $5$ is not divisible by $25$.
:::

The reduction modulo $p$ shows why the shift by 1 is the right one. The Frobenius map gives $(x + 1)^p \equiv x^p + 1$ modulo $p$, so $\Phi_p(x + 1) \equiv x^{p - 1}$. In the same way, $\Phi_p(x) \equiv (x - 1)^{p-1}$ modulo $p$. A polynomial that becomes an Eisenstein polynomial at $p$ after the shift $x \mapsto x + a$ always has the form $(x - a)^n$ times a constant modulo $p$. This gives a quick way to rule out a shift.

::: example ex:irrt-no-shift (No shift works for $x^5 - x - 1$)
Suppose $f = x^5 - x - 1$ and $f(x + a)$ is an Eisenstein polynomial at $p$. Then $f \equiv (x - a)^5$ modulo $p$. The coefficient of $x^4$ gives $5a \equiv 0$, and the coefficient of $x$ gives $5a^4 \equiv -1$. If $p = 5$, the second congruence reads $0 \equiv -1$. If $p \neq 5$, the first one gives $a \equiv 0$, and then the second one again reads $0 \equiv -1$. So no shift and no prime work, and we needed @sec:irrt-mod-p for this polynomial.
:::

## A search for a prime and a shift

For a polynomial with integer coefficients, a computer can try the shifts $a = 0, 1, -1, 2, -2, \dots$ up to a bound. For each shift, the candidate primes are the prime factors of the constant term $f(a)$ of $f(x + a)$.

::: algorithm alg:irrt-eisenstein (Search for Eisenstein's criterion)
1. for $a = 0, 1, -1, 2, -2, \dots$ up to a bound
2. | compute $g(x) = f(x + a)$ by Horner's rule
3. | for each prime $p$ up to a bound that divides $g(0)$
4. | | if $g$ is an Eisenstein polynomial at $p$, return $p$ and $a$
5. return "no prime and shift found"
:::

```go file=examples/A4/irreducible/irreducible.go region=eisenstein
// IsEisenstein reports whether f = a_n x^n + ... + a_0 of degree n >= 1
// satisfies Eisenstein's criterion at the prime p: p divides a_0, ...,
// a_(n-1), p does not divide a_n, and p^2 does not divide a_0.
func IsEisenstein(f zpoly.Poly, p int64) bool {
    n := f.Deg()
    if n < 1 {
        return false
    }
    bp := big.NewInt(p)
    r := new(big.Int)
    for i := 0; i < n; i++ {
        if r.Rem(f.Coeff(i), bp).Sign() != 0 {
            return false
        }
    }
    if r.Rem(f.Lead(), bp).Sign() == 0 {
        return false
    }
    return r.Rem(f.Coeff(0), new(big.Int).Mul(bp, bp)).Sign() != 0
}

// EisensteinSearch looks for a shift a with |a| <= maxShift, in the order
// 0, 1, -1, 2, -2, ..., and a prime p such that f(x + a) satisfies
// Eisenstein's criterion at p. The candidates for p are the prime factors of
// the constant term of f(x + a), found by trial division up to primeBound.
// It returns ok = false when no pair is found.
func EisensteinSearch(f zpoly.Poly, maxShift, primeBound int64) (p, a int64, ok bool) {
    for k := int64(0); k <= 2*maxShift; k++ {
        a = (k + 1) / 2
        if k%2 == 0 {
            a = -a
        }
        g := Shift(f, a)
        c := new(big.Int).Abs(g.Coeff(0))
        for _, q := range primesUpTo(primeBound) {
            if new(big.Int).Rem(c, big.NewInt(q)).Sign() == 0 && IsEisenstein(g, q) {
                return q, a, true
            }
        }
    }
    return 0, 0, false
}
```

The search is a one-sided test. When it succeeds, $f$ is irreducible. When it fails, we learn nothing: $x^4 + 4$ is reducible, and $x^5 - x - 1$ is irreducible, and the search fails for both. The tests of the package check that the search finds $p$ and the shift $1$ for $\Phi_p$ with $p \leq 31$, and the prime $3$ with the shift $1$ for $\Phi_9 = x^6 + x^3 + 1$.

::: check chk:irrt-eisenstein
1. Which of $x^4 - 6x + 3$, $x^4 + 4x^2 + 8$, $5x^3 + 7x + 14$ and $x^3 + 9x + 18$ are Eisenstein polynomials, and at which primes?
2. Show that $x^2 + x + 2$ becomes an Eisenstein polynomial after a shift.
3. Prove that $x^{10} - 6$ is irreducible over $\mathbb{Q}$.
4. Compute $\Phi_3(x + 1)$, and check that it is an Eisenstein polynomial at 3.
:::
