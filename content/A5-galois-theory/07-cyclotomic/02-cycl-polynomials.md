---
title: Cyclotomic polynomials
---

The minimal polynomial of $\zeta_n$ must have $\zeta_n$ as a root, and every root of it is a conjugate of $\zeta_n$. The natural guess is the product of $x - \zeta$ over the primitive $n$-th roots $\zeta$. This section builds that product and shows that its coefficients are integers.

## Definition and the product formula

::: definition def:cycl-cyclotomic-polynomial (Cyclotomic polynomial)
Let $n \geq 1$. The $n$-th **cyclotomic polynomial** is
$$ \Phi_n(x) = \prod_{\substack{1 \leq a \leq n \\ \gcd(a, n) = 1}} (x - \zeta_n^a) , $$
the product of $x - \zeta$ over the primitive $n$-th roots of unity $\zeta$ in $\mathbb{C}$.
:::

::: lean def:cycl-cyclotomic-polynomial
:::

So $\Phi_n$ is monic of degree $\varphi(n)$. For a prime $p$, every $p$-th root of unity other than 1 is primitive, so
$$ \Phi_p(x) = \frac{x^p - 1}{x - 1} = x^{p-1} + x^{p-2} + \dots + x + 1 . $$
This is the polynomial of A4 (@prop:irrt-cyclotomic-prime). Also $\Phi_1 = x - 1$, $\Phi_2 = x + 1$ and $\Phi_4 = (x - i)(x + i) = x^2 + 1$.

::: proposition prop:cycl-product (The product formula)
For every $n \geq 1$,
$$ x^n - 1 = \prod_{d \mid n} \Phi_d(x) . $$
:::

::: proof
In $\mathbb{C}$, $x^n - 1$ is the product of $x - a$ over the $n$ roots $a$ of unity. Each root $a$ has an order $d$ with $d \mid n$, and then $a$ is a primitive $d$-th root of unity. Conversely each primitive $d$-th root with $d \mid n$ is an $n$-th root. Grouping the factors $x - a$ by the order of $a$ gives the product of the $\Phi_d$.
:::

::: lean prop:cycl-product
:::

Comparing degrees gives $\sum_{d \mid n} \varphi(d) = n$, which is @prop:cos-phi-sum again. For $n = 12$ the formula reads
$$ x^{12} - 1 = \Phi_1\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12} = (x - 1)(x + 1)(x^2 + x + 1)(x^2 + 1)(x^2 - x + 1)(x^4 - x^2 + 1) . $$
@fig:cycl-divisors places these factors on the divisors of 12. The polynomial $x^d - 1$ for $d \mid 12$ is the product of the factors at and below $d$.

::: figure fig:cycl-divisors {fig=a5-cycl-divisors width=0.9}
The divisors of 12, ordered by divisibility, with $\Phi_d$ at each divisor $d$. The factors below and at $d$ multiply to $x^d - 1$. For example $x^6 - 1 = \Phi_1\Phi_2\Phi_3\Phi_6$, the shaded set below 6.
:::

## Integer coefficients

The definition of $\Phi_n$ uses complex numbers, but the examples have integer coefficients. The product formula explains why.

::: theorem thm:cycl-integer-coeffs (Cyclotomic polynomials have integer coefficients)
For every $n \geq 1$, $\Phi_n$ is a monic polynomial in $\mathbb{Z}[x]$.
:::

::: proof
By strong induction on $n$. For $n = 1$, $\Phi_1 = x - 1$. Let $n > 1$, and suppose that $\Phi_d \in \mathbb{Z}[x]$ for every $d < n$. By @prop:cycl-product, $x^n - 1 = \Phi_n g$ with
$$ g = \prod_{d \mid n, \ d < n} \Phi_d . $$
By induction $g$ is monic with integer coefficients. Division by a monic polynomial needs no division of coefficients. So there are $q, r \in \mathbb{Z}[x]$ with $x^n - 1 = qg + r$ and $\deg r < \deg g$. In $\mathbb{C}[x]$ the quotient and remainder are unique, and $x^n - 1 = \Phi_n g + 0$. So $\Phi_n = q$, which lies in $\mathbb{Z}[x]$.
:::

::: lean thm:cycl-integer-coeffs
:::

The proof is an algorithm. Start from $x^n - 1$ and divide out $\Phi_d$ for each proper divisor $d$ of $n$, smallest first. Each division is exact and stays in $\mathbb{Z}[x]$.

::: algorithm alg:cycl-phi (Cyclotomic polynomials by division)
1. $f \gets x^n - 1$
2. for each divisor $d$ of $n$ with $d < n$:
3. | compute $\Phi_d$ by this algorithm, and replace $f$ by the quotient $f/\Phi_d$
4. return $f$, which is $\Phi_n$
:::

```go file=examples/A5/cyclotomic/cyclotomic.go region=phi
var memo = map[int]zpoly.Poly{}

// Phi returns the cyclotomic polynomial Phi_n over Z. Since x^n - 1 is the
// product of Phi_d over the divisors d of n, Phi_n is x^n - 1 divided by
// Phi_d for each proper divisor d. Each Phi_d is monic, so each division
// is exact over Z and leaves integer coefficients.
func Phi(n int) zpoly.Poly {
    if f, ok := memo[n]; ok {
        return f
    }
    f := zpoly.Monomial(1, n).Sub(zpoly.New(1)) // x^n - 1
    for d := 1; d < n; d++ {
        if n%d == 0 {
            q, r, err := zpoly.DivModMonic(f, Phi(d))
            if err != nil || !r.IsZero() {
                panic("cyclotomic: inexact division")
            }
            f = q
        }
    }
    memo[n] = f
    return f
}
```

The function keeps each $\Phi_d$ in a table, so that $\Phi_d$ is computed once. The coefficients are big integers from the package `zpoly` of A4. The test `TestTable` checks the table below, and `TestProduct` checks the degree $\varphi(n)$ and the product formula for $n \leq 60$.

| $n$ | $\Phi_n(x)$ | $n$ | $\Phi_n(x)$ |
| --- | --- | --- | --- |
| 1 | $x - 1$ | 7 | $x^6 + x^5 + x^4 + x^3 + x^2 + x + 1$ |
| 2 | $x + 1$ | 8 | $x^4 + 1$ |
| 3 | $x^2 + x + 1$ | 9 | $x^6 + x^3 + 1$ |
| 4 | $x^2 + 1$ | 10 | $x^4 - x^3 + x^2 - x + 1$ |
| 5 | $x^4 + x^3 + x^2 + x + 1$ | 11 | $x^{10} + x^9 + \dots + x + 1$ |
| 6 | $x^2 - x + 1$ | 12 | $x^4 - x^2 + 1$ |

Two patterns in the table hold in general. For a prime power, $\Phi_{p^k}(x) = \Phi_p(x^{p^{k-1}})$, as in $\Phi_8 = \Phi_2(x^4)$ and $\Phi_9 = \Phi_3(x^3)$. For odd $m > 1$, $\Phi_{2m}(x) = \Phi_m(-x)$, as in $\Phi_6$ and $\Phi_{10}$. Both follow by comparing roots, as @exr:cycl-small-phi asks.

Every $\Phi_n$ with $n \geq 2$ is a palindrome: its coefficients read the same backward. Put $x = 0$ in the product formula: $-1 = \prod_{d \mid n} \Phi_d(0)$ with $\Phi_1(0) = -1$. Induction on $n$ gives $\Phi_n(0) = 1$ for $n \geq 2$. The reversed polynomial $x^{\varphi(n)}\Phi_n(1/x)$ then has leading coefficient 1, and its roots are the inverses of the primitive roots. These are the primitive roots again, so the reversed polynomial is $\Phi_n$.

## Larger coefficients

In the table every coefficient is $0$, $1$ or $-1$. The pattern lasts for a long time (@fig:cycl-phi-table), and then it breaks.

::: figure fig:cycl-phi-table {fig=a5-cycl-phi-table width=0.95}
The coefficients of $\Phi_n$ for $n \leq 30$, one row for each $n$, from the constant term on the left. Dark cells are $1$, light cells are $-1$ and empty cells are 0. Below, the first coefficients of $\Phi_{105}$, with the $-2$ at $x^7$ marked.
:::

::: proposition prop:cycl-phi105 (A coefficient of absolute value 2) {lean="none: the statement is a computation of the coefficients of a polynomial of degree 48, which is left to a later pass"}
The coefficients of $\Phi_{105}$ at $x^7$ and at $x^{41}$ are both $-2$.
:::

::: proof
Let $N$ be the product of $x^m - 1$ over $m = 105, 3, 5, 7$, and $D$ the product over $m = 1, 15, 21, 35$. By @prop:cycl-product each $x^m - 1$ is the product of the $\Phi_d$ with $d \mid m$. A divisor $d$ of 105 other than 105 divides as many of the numerators as of the denominators. For instance $d = 3$ divides 105 and 3 above, and 15 and 21 below. So $\Phi_{105} = N/D$.

Now compute modulo $x^8$. There $x^m - 1 \equiv -1$ for $m \geq 8$. The signs cancel, and
$$ \Phi_{105} \equiv \frac{(1 - x^3)(1 - x^5)(1 - x^7)}{1 - x} \equiv (1 - x^3 - x^5 - x^7)(1 + x + \dots + x^7) \pmod{x^8} . $$
The coefficient of $x^7$ on the right is $1 - 1 - 1 - 1 = -2$. Since $\Phi_{105}$ is a palindrome of degree $\varphi(105) = 48$, the coefficient at $x^{48 - 7} = x^{41}$ is also $-2$.
:::

The same computation gives $\Phi_{105} = 1 + x + x^2 - x^5 - x^6 - 2x^7 - \dots$. The number $105 = 3 \cdot 5 \cdot 7$ is the least $n$ with three distinct odd prime factors. The test `TestPhi105` checks that every $\Phi_n$ with $n < 105$ has coefficients in $\{-1, 0, 1\}$, and that $\Phi_{105}$ has $-2$ at exactly $x^7$ and $x^{41}$.

::: check chk:cycl-polynomials
1. Use the product formula to compute $\Phi_{15}$ from $x^{15} - 1$.
2. What is $\Phi_n(1)$ for $n = 2, 3, 4, 6$?
3. Why does the proof of @thm:cycl-integer-coeffs need the divisor $g$ to be monic?
:::
