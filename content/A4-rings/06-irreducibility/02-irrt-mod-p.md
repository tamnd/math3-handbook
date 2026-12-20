---
title: Reduction modulo a prime
---

A factorization over $\mathbb{Z}$ stays a factorization when we read every coefficient modulo a prime $p$. So if a polynomial does not factor modulo $p$, it cannot factor over $\mathbb{Z}$. This turns a question about infinitely many candidate factors into a finite search over $\mathbb{F}_p$.

## The reduction map

::: definition def:irrt-reduction (Reduction modulo p)
Let $p$ be a prime. For $f = a_n x^n + \dots + a_1 x + a_0$ in $\mathbb{Z}[x]$, the **reduction modulo $p$** of $f$ is the polynomial
$$ \overline{f} = \overline{a_n} x^n + \dots + \overline{a_1} x + \overline{a_0} \quad \text{in } \mathbb{F}_p[x] , $$
where $\overline{a}$ is the class of the integer $a$ modulo $p$.
:::

::: lean def:irrt-reduction
:::

The sum and the product of two polynomials are computed from sums and products of their coefficients. The map $a \mapsto \overline{a}$ from $\mathbb{Z}$ to $\mathbb{F}_p$ is a ring homomorphism, so
$$ \overline{f + g} = \overline{f} + \overline{g} , \qquad \overline{fg} = \overline{f} \, \overline{g} , \qquad \overline{1} = 1 . $$
So $f \mapsto \overline{f}$ is a ring homomorphism from $\mathbb{Z}[x]$ onto $\mathbb{F}_p[x]$. Its kernel is the ideal $p\mathbb{Z}[x]$ of the polynomials whose coefficients are all divisible by $p$. The degree can only fall: $\deg \overline{f} \leq \deg f$, with equality exactly when $p$ does not divide the leading coefficient $a_n$.

For example, $f = 3x^3 + 5x^2 - x + 4$ has $\overline{f} = x^3 + x^2 + x$ modulo 2 and $\overline{f} = 2x^2 + 2x + 1$ modulo 3. The first reduction keeps the degree, and the second one loses it.

## The test

::: theorem thm:irrt-mod-p (Irreducible modulo p)
Let $f \in \mathbb{Z}[x]$ be primitive of degree $n \geq 1$, and let $p$ be a prime that does not divide the leading coefficient of $f$. If $\overline{f}$ is irreducible in $\mathbb{F}_p[x]$, then $f$ is irreducible in $\mathbb{Z}[x]$ and in $\mathbb{Q}[x]$.
:::

::: proof
Suppose $f = gh$ in $\mathbb{Z}[x]$, where neither $g$ nor $h$ is a unit. If $g$ were a constant $c$, then $c$ would divide every coefficient of $f$, so $c = \pm 1$ since $f$ is primitive, and $g$ would be a unit. So $\deg g \geq 1$, and in the same way $\deg h \geq 1$.

The leading coefficient $a_n$ of $f$ is the product of the leading coefficients of $g$ and $h$. Since $p \nmid a_n$, the prime $p$ divides neither of them. So $\deg \overline{g} = \deg g \geq 1$ and $\deg \overline{h} = \deg h \geq 1$. Reduction is a homomorphism, so $\overline{f} = \overline{g} \, \overline{h}$ is a product of two polynomials of smaller degree. This contradicts the irreducibility of $\overline{f}$. So $f$ is irreducible in $\mathbb{Z}[x]$, and by @prop:pring-irreducible-over-fraction-field it is irreducible in $\mathbb{Q}[x]$ too.
:::

::: lean thm:irrt-mod-p
:::

The hypothesis on the leading coefficient is needed.

::: pitfall pit:irrt-leading-coefficient (The degree must survive)
The polynomial $f = 2x^2 + 3x + 1 = (2x + 1)(x + 1)$ is primitive and reducible. Modulo 2 it becomes $\overline{f} = x + 1$, which is irreducible. There is no contradiction with @thm:irrt-mod-p, since $2$ divides the leading coefficient: the factor $2x + 1$ became the unit $1$. When the degree falls, a factor can turn into a unit, and the test says nothing.
:::

The converse of the theorem is false. The polynomial $x^2 + 1$ is irreducible over $\mathbb{Q}$, but modulo 2 it is $(x + 1)^2$, and modulo 5 it is $(x - 2)(x + 2)$. A polynomial can be reducible modulo some primes and irreducible modulo others. @sec:irrt-x4-plus-1 gives a polynomial that is reducible modulo every prime, although it is irreducible over $\mathbb{Q}$.

::: example ex:irrt-mod-3 (A quintic modulo 3)
Let $f = x^5 - x - 1$. It is monic, so every prime keeps its degree. Modulo 2 it is $x^5 + x + 1 = (x^2 + x + 1)(x^3 + x^2 + 1)$, so the prime 2 does not help. Modulo 3 it is $x^5 + 2x + 2$, which has no root in $\mathbb{F}_3$ and no irreducible factor of degree 2. The test of the next subsection checks this, and @alg:irrt-finite-field does it by a search. So $\overline{f}$ is irreducible over $\mathbb{F}_3$, and $f$ is irreducible over $\mathbb{Q}$.
:::

## Testing irreducibility over the field of p elements

The theorem needs a test of irreducibility over $\mathbb{F}_p$. The simplest test is trial division. If $f = gh$ with $\deg g \leq \deg h$, then $\deg g \leq n/2$. We may also take $g$ monic, after we move its leading coefficient into $h$. So it suffices to try the monic polynomials of degree at most $n/2$.

::: algorithm alg:irrt-finite-field (Irreducibility over $\mathbb{F}_p$ by trial division)
1. let $n = \deg f$
2. for $d = 1, 2, \dots, \lfloor n/2 \rfloor$
3. | for each monic $g$ of degree $d$ over $\mathbb{F}_p$
4. | | if $g$ divides $f$, return "reducible"
5. return "irreducible"
:::

The package `irreducible` lists the monic polynomials of degree $d$ with the function `Monics`, and it divides with the function `Mod` of the package `fpoly` of Chapter 2.

```go file=examples/A4/irreducible/irreducible.go region=trial
// IsIrreducibleFp reports whether f of degree n >= 1 is irreducible over
// F_p, by trial division: f is reducible exactly when some monic g with
// 1 <= deg g <= n/2 divides f, since a factorization f = gh has a factor of
// degree at most n/2.
func IsIrreducibleFp(f fpoly.Poly) bool {
    n := f.Deg()
    if n < 1 {
        return false
    }
    for d := 1; 2*d <= n; d++ {
        for _, g := range Monics(f.P, d) {
            if f.Mod(g).IsZero() {
                return false
            }
        }
    }
    return true
}
```

There are $p^d$ monic polynomials of degree $d$, so the search makes about $p^{n/2}$ divisions in the worst case. For the small primes and degrees of this chapter that is fast. @sec:irrt-factoring describes methods whose cost grows only like a power of $n$ and $\log p$.

## The degrees of the factors

Even when $\overline{f}$ is reducible, its factorization tells us something. A factor of $f$ over $\mathbb{Z}$ reduces to a factor of $\overline{f}$ of the same degree, and the factorization of $\overline{f}$ is unique. So the degrees modulo $p$ limit the degrees over $\mathbb{Z}$.

::: proposition prop:irrt-mod-p-degrees (Factor degrees modulo p)
Let $f \in \mathbb{Z}[x]$ be primitive of degree $n$, and let $p$ be a prime that does not divide the leading coefficient of $f$. Let $\overline{f} = c\, g_1 g_2 \cdots g_r$, with $c \in \mathbb{F}_p$ and monic irreducible $g_i$ of degrees $d_1, \dots, d_r$. If $f$ has a factor of degree $k$ in $\mathbb{Z}[x]$, then $k$ is a sum of some of the numbers $d_1, \dots, d_r$.
:::

::: proof
Let $f = gh$ with $\deg g = k$. As in the proof of @thm:irrt-mod-p, the prime $p$ divides neither leading coefficient, so $\deg \overline{g} = k$ and $\overline{g}$ divides $\overline{f}$. Write $\overline{g}$ as a constant times a product of monic irreducibles. Each of them divides $\overline{f}$, so by unique factorization in $\mathbb{F}_p[x]$ (@prop:minp-unique-factorization) the factors of $\overline{g}$ are some of the $g_i$, each used at most as often as in $\overline{f}$. So $k = \deg \overline{g}$ is the sum of their degrees.
:::

So each prime gives a set of possible degrees for a factor, and a factor over $\mathbb{Z}$ must have a degree in all these sets. When the sets have no common degree $k$ with $1 \leq k \leq n - 1$, the polynomial $f$ is irreducible. The function `FactorDegrees` of the package returns the list $d_1, \dots, d_r$ in increasing order.

::: example ex:irrt-degree-patterns (Two primes together)
Take again $f = x^5 - x - 1$. Modulo 2 the factor degrees are $2, 3$, so a factor of $f$ over $\mathbb{Z}$ has degree $2$ or $3$. Modulo 23 the factor degrees are $1, 4$, so a factor has degree $1$ or $4$. No degree is in both sets, so $f$ is irreducible. Neither prime by itself proves this. @fig:irrt-mod-p-degrees shows the degrees modulo all primes below 50.
:::

::: figure fig:irrt-mod-p-degrees {fig=a4-irrt-mod-p-degrees width=0.95}
The degrees of the irreducible factors of $x^5 - x - 1$ modulo each prime $p < 50$. Each row is one prime, and each bar is one factor, with length equal to its degree. Four patterns occur below 50: $5$; $2, 3$; $1, 4$; and $1, 1, 3$. Each row with one bar proves irreducibility by itself, and the rows $2, 3$ and $1, 4$ prove it together.
:::

The patterns in the figure are not random. For a monic $f$ of degree $n$ whose reductions have no repeated factor, the pattern modulo $p$ is the cycle type of a permutation of the $n$ complex roots of $f$. A5 explains this with the Galois group of $f$. A theorem of Frobenius says that each cycle type in the group occurs for a positive fraction of the primes.

::: check chk:irrt-mod-p
1. Reduce $f = 6x^3 + 4x^2 - 3x + 9$ modulo 2, 3 and 5. For which of these primes does $\deg \overline{f} = \deg f$?
2. Show with @thm:irrt-mod-p that $x^3 + 3x^2 + 4x + 7$ is irreducible over $\mathbb{Q}$, by reduction modulo 2.
3. A primitive $f$ of degree 6 has the factor degrees $3, 3$ modulo one prime and $1, 5$ modulo another. Is $f$ irreducible?
4. Why can we not use $p = 2$ in @thm:irrt-mod-p for $f = 2x^3 + x + 1$?
:::
