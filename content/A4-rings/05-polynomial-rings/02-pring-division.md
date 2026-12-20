---
title: Division with remainder
---

The school volumes divide polynomials with real coefficients, and A2 divides polynomials over any field. Over $\mathbb{Z}$ the division can fail: no polynomial $q$ with integer coefficients has $x^2 - 2xq$ of degree less than $1$, since the leading coefficient of $2xq$ is even. The trouble is the leading coefficient $2$ of the divisor, which is not a unit. This section shows that a monic divisor always works, over every commutative ring.

## Division by a monic polynomial

::: theorem thm:pring-division (Division by a monic polynomial)
Let $R$ be a commutative ring, and let $g \in R[x]$ be a monic polynomial of degree $n \geq 0$. For every $f$ in $R[x]$ there are unique polynomials $q$ and $r$ in $R[x]$ with
$$ f = qg + r , \qquad r = 0 \text{ or } \deg r < n . $$
The same holds when the leading coefficient of $g$ is a unit of $R$.
:::

::: proof
Existence, by induction on the degree of $f$. If $f = 0$ or $\deg f < n$, take $q = 0$ and $r = f$. Let $\deg f = m \geq n$, with leading coefficient $a$. Then $f_1 = f - a x^{m - n} g$ has no term of degree $m$, since $g$ is monic. So $f_1 = 0$ or $\deg f_1 < m$. By induction $f_1 = q_1 g + r$ with $r = 0$ or $\deg r < n$, and $f = (a x^{m-n} + q_1) g + r$.

Uniqueness. Let $qg + r = q'g + r'$, both with remainders of the right kind. Then $(q - q')g = r' - r$. If $q \neq q'$, the leading coefficient of $(q - q')g$ is that of $q - q'$, times $1$, so it is not zero. By @prop:pring-degree the left side has degree at least $n$, while the right side is $0$ or has degree less than $n$. So $q = q'$, and then $r = r'$. If the leading coefficient $u$ of $g$ is a unit, apply the result to the monic polynomial $u^{-1}g$.
:::

::: lean thm:pring-division
:::

The proof is long division, as in the school volumes. Each step removes the leading term of the remainder. @fig:pring-long-division lays out the steps for $x^4 + 3x + 1$ divided by $x^2 - x + 2$.

::: figure fig:pring-long-division {fig=a4-pring-long-division width=0.85}
Long division of $x^4 + 3x + 1$ by $x^2 - x + 2$ in $\mathbb{Z}[x]$. Each row of cells is a polynomial, with one column for each power of $x$. The terms $x^2$, $x$ and $-1$ of the quotient each remove a leading term. The quotient is $x^2 + x - 1$, and the remainder is $3$.
:::

::: example ex:pring-long-division (A division over the integers)
Divide $f = x^4 + 3x + 1$ by $g = x^2 - x + 2$ in $\mathbb{Z}[x]$. The steps are
$$ \begin{aligned} f - x^2 g &= x^3 - 2x^2 + 3x + 1 , \\ (x^3 - 2x^2 + 3x + 1) - x g &= -x^2 + x + 1 , \\ (-x^2 + x + 1) + g &= 3 . \end{aligned} $$
So $f = (x^2 + x - 1) g + 3$. Each coefficient of the quotient is an integer, since we never divide by anything but the leading coefficient $1$.
:::

The package `zpoly` divides in the same way. It allows a divisor with leading coefficient $1$ or $-1$, the units of $\mathbb{Z}$, and it returns an error for any other divisor:

```go file=examples/A4/zpoly/zpoly.go region=divmonic
// DivModMonic returns q and r with f = q g + r and deg r < deg g. The
// leading coefficient u of g must be 1 or -1. Each step removes the leading
// term of r with the multiple (lead r / u) x^(deg r - deg g) of g, and the
// quotient lead r / u is an integer because u is a unit of Z.
func DivModMonic(f, g Poly) (q, r Poly, err error) {
    if g.IsZero() || g.Lead().CmpAbs(big.NewInt(1)) != 0 {
        return Zero(), Zero(), ErrNotMonic
    }
    u := g.Lead()
    q, r = Zero(), f
    for !r.IsZero() && r.Deg() >= g.Deg() {
        a := new(big.Int).Mul(r.Lead(), u) // lead r / u, since u = 1/u
        t := Monomial(1, r.Deg()-g.Deg()).Scale(a)
        q = q.Add(t)
        r = r.Sub(t.Mul(g))
    }
    return q, r, nil
}
```

Over a field $F$ every nonzero polynomial has a unit as its leading coefficient. So $F[x]$ has division with remainder by every nonzero $g$, and the degree is a Euclidean function (@def:ufd-euclidean). This is how Chapter 4 proved that $F[x]$ is a PID (@cor:ufd-polynomial-field). The ring $\mathbb{Z}[x]$ is not a PID (@exr:ufd-zx-not-pid), so no Euclidean function exists on it.

## The factor theorem in a ring

Divide by the monic polynomial $x - c$. The remainder is a constant, and the school volumes found its value (@thm:rft-remainder, @thm:rft-factor). The same proof works over every commutative ring.

::: proposition prop:pring-factor-theorem (The remainder theorem and the factor theorem)
Let $R$ be a commutative ring, $f \in R[x]$ and $c \in R$.

1. $f = (x - c)q + f(c)$ for a polynomial $q$ in $R[x]$.
2. $x - c$ divides $f$ exactly when $f(c) = 0$.
3. The kernel of evaluation at $c$ is the ideal $(x - c)$, and $R[x]/(x - c) \cong R$.
:::

::: proof
By @thm:pring-division, $f = (x - c)q + r$ with $r$ a constant. Evaluation at $c$ is a homomorphism (@prop:pring-universal), so $f(c) = 0 \cdot q(c) + r = r$. This is part 1, and part 2 follows from it. The kernel of evaluation consists of the $f$ with $f(c) = 0$, which are the multiples of $x - c$ by part 2. The map is onto, since a constant $a$ goes to $a$. The first isomorphism theorem (@thm:rquo-first-isomorphism) gives part 3.
:::

::: lean prop:pring-factor-theorem
:::

## How many roots

Chapter 3 proved that a nonzero polynomial over a domain has at most as many roots as its degree (@prop:idom-roots). The factor theorem gives a sharper form.

::: theorem thm:pring-roots (Roots and linear factors)
Let $R$ be a domain, and let $f \in R[x]$ be nonzero of degree $n$. If $c_1, \dots, c_k$ are distinct roots of $f$ in $R$, then
$$ (x - c_1)(x - c_2) \cdots (x - c_k) \text{ divides } f . $$
So $f$ has at most $n$ roots in $R$.
:::

::: proof
Induction on $k$. For $k = 1$ this is @prop:pring-factor-theorem. Let $k \geq 2$. Write $f = (x - c_1)q$. For $j \geq 2$,
$$ 0 = f(c_j) = (c_j - c_1) q(c_j) , $$
and $c_j - c_1 \neq 0$. Since $R$ is a domain, $q(c_j) = 0$. So $c_2, \dots, c_k$ are $k - 1$ distinct roots of $q$, and by induction $(x - c_2) \cdots (x - c_k)$ divides $q$. Then the product of all $k$ factors divides $f$. This product is monic of degree $k$, so its multiples that are not zero have degree at least $k$ by @prop:pring-degree. So $k \leq n$.
:::

::: lean thm:pring-roots
:::

The domain is needed. In $\mathbb{Z}/8$, the polynomial $x^2 - 1$ has the four roots $1, 3, 5, 7$ (@fig:pring-roots-z8). It also has two different factorizations into monic linear factors,
$$ x^2 - 1 = (x - 1)(x + 1) = (x - 3)(x + 3) , $$
since $9 = 1$ in $\mathbb{Z}/8$. And $(x - 1)(x - 3) = x^2 + 4x + 3$ does not divide $x^2 - 1$: both are monic of degree $2$, and they differ.

::: figure fig:pring-roots-z8 {fig=a4-pring-roots-z8 width=0.8}
The values of $x^2 - 1$ at the eight elements of $\mathbb{Z}/8$, as bars of height $0$ to $7$. The four marked points $1, 3, 5, 7$ are roots. A polynomial of degree $2$ over a domain has at most two roots.
:::

Over $\mathbb{F}_p$ the theorem gives a product formula. Each $a$ in $\mathbb{F}_p$ is a root of $x^p - x$ by Fermat's little theorem. So the product of the $p$ factors $x - a$ divides $x^p - x$. Both are monic of degree $p$, so
$$ x^p - x = \prod_{a \in \mathbb{F}_p} (x - a) . $$ {#eq:pring-fermat-product}
This is a polynomial identity, not only an identity of functions. @exr:pring-lagrange takes Wilson's theorem from it.

::: pitfall pit:pring-function (A polynomial is not its function)
Over $\mathbb{F}_2$ the polynomials $x^2 + x$ and $0$ give the same function, since both are $0$ at $0$ and at $1$. They are different polynomials. Over an infinite domain this cannot happen: if $f$ and $g$ agree at infinitely many points, then $f - g$ has infinitely many roots, so $f - g = 0$ by @thm:pring-roots.
:::

::: check chk:pring-division
1. Divide $x^3 + 2x + 5$ by $x - 2$ in $\mathbb{Z}[x]$, and check the remainder with @prop:pring-factor-theorem.
2. Divide $3x^3 + x$ by $x^2 + 1$ in $(\mathbb{Z}/4)[x]$.
3. Find the roots of $x^2 - 4$ in $\mathbb{Z}/12$, and write $x^2 - 4$ as a product of monic linear factors in two different ways.
:::
