---
title: Content and primitive polynomials
---

The polynomial $12x^2 + 18x + 6$ has the common factor $6$ in its coefficients, and $12x^2 + 18x + 6 = 6(2x^2 + 3x + 1)$. The factor $6$ is a constant, and over $\mathbb{Q}$ it is a unit. Over $\mathbb{Z}$ it is not: in $\mathbb{Z}[x]$ the factorization into irreducibles is $2 \cdot 3 \cdot (2x + 1)(x + 1)$, with two constant factors. This section splits off the constant part of a polynomial over a UFD.

From now on in this chapter, $R$ is a UFD and $K = \operatorname{Frac} R$ is its field of fractions. The main cases are $R = \mathbb{Z}$ with $K = \mathbb{Q}$, and $R = F[t]$ with $K = F(t)$.

## Content

In a UFD every finite set of elements has a greatest common divisor, unique up to associates (@sec:ufd-ufd). Write each element as a unit times a product of primes, with exponents $0$ allowed. Then the gcd takes the least exponent of each prime.

::: definition def:pring-content (Content)
Let $f = a_0 + a_1 x + \dots + a_n x^n$ be a nonzero polynomial in $R[x]$. The **content** of $f$, written $\operatorname{cont}(f)$, is a greatest common divisor of the coefficients $a_0, \dots, a_n$.
:::

::: lean def:pring-content
:::

The content is defined up to associates. In $\mathbb{Z}[x]$ we choose the sign so that $f / \operatorname{cont}(f)$ has a positive leading coefficient, and this is what the package `zpoly` returns. So $\operatorname{cont}(12x^2 + 18x + 6) = 6$ and $\operatorname{cont}(-6x^2 + 4) = -2$.

::: definition def:pring-primitive (Primitive polynomial)
A nonzero polynomial $f$ in $R[x]$ is a **primitive polynomial** when its content is a unit. Equivalently, no prime element of $R$ divides all coefficients of $f$.
:::

::: lean def:pring-primitive
:::

The two forms agree, since a non-unit content has a prime factor, and that prime divides every coefficient. Every monic polynomial is primitive. Over a field every nonzero element is a unit, so every nonzero polynomial is primitive, and the idea gives nothing.

::: example ex:pring-primitive (Primitive and not)
1. In $\mathbb{Z}[x]$, $2x^2 + 3x + 1$ and $6x^2 + 10x + 15$ are primitive. The second has no coefficient equal to $\pm 1$, and every two of its coefficients share a prime, but no prime divides all three.
2. In $\mathbb{Z}[x]$, $4x + 6$ is not primitive. Its content is $2$.
3. In $R[y]$ with $R = \mathbb{Q}[x]$, the polynomial $x y^2 + x^2 y + x$ has content $x$, and $y^2 + x y + 1$ is primitive.
:::

## The primitive part

::: proposition prop:pring-content-primitive (Content times a primitive polynomial)
Every nonzero $f$ in $R[x]$ is a product $f = c f_1$ with $c = \operatorname{cont}(f)$ in $R$ and $f_1$ primitive. If also $f = d g_1$ with $d \in R$ and $g_1$ primitive, then $d = uc$ and $g_1 = u^{-1} f_1$ for a unit $u$ of $R$.
:::

::: proof
The content $c$ divides each coefficient $a_i$, so $a_i = c b_i$ with $b_i \in R$, and $f = c f_1$ with $f_1 = \sum b_i x^i$. For each prime $p$, the least exponent of $p$ in the $a_i$ is its exponent in $c$ plus its least exponent in the $b_i$. The first two are equal by the choice of $c$, so the least exponent in the $b_i$ is $0$. So no prime divides all $b_i$, and $f_1$ is primitive.

Now let $f = d g_1$ with $g_1$ primitive. The same count of exponents, with $d$ in place of $c$, shows that $d$ is a gcd of the coefficients of $f$. So $d \sim c$ (@def:ufd-associates), say $d = uc$. Then $c f_1 = uc g_1$, and since $R[x]$ is a domain, $f_1 = u g_1$.
:::

::: lean prop:pring-content-primitive
:::

We call $f_1$ the *primitive part* of $f$. It is unique up to a unit of $R$. @fig:pring-content shows the split for $12x^2 + 18x + 6$.

::: figure fig:pring-content {fig=a4-pring-content width=0.85}
The polynomial $12x^2 + 18x + 6$ as a row of three coefficient cells, split into the content $6$ and the row $2, 3, 1$ of the primitive part. Each coefficient is drawn as its prime factors: the factors $2$ and $3$ common to all three cells move to the content, and the rest stays in the primitive part.
:::

The same split works for a polynomial with coefficients in $K$. First clear the denominators, then take out the content.

::: proposition prop:pring-content-fraction (Polynomials over the field of fractions)
Every nonzero $h$ in $K[x]$ is a product $h = c f_1$ with $c \in K$, $c \neq 0$, and $f_1$ a primitive polynomial in $R[x]$. If also $h = d g_1$ with $d \in K$ and $g_1$ primitive in $R[x]$, then $d = uc$ and $g_1 = u^{-1} f_1$ for a unit $u$ of $R$.
:::

::: proof
Let $b \in R$ be the product of the denominators of the coefficients of $h$. Then $bh$ lies in $R[x]$, and @prop:pring-content-primitive gives $bh = c' f_1$. So $h = (c'/b) f_1$. For uniqueness, let $c f_1 = d g_1$, and write $d/c = s/t$ with $s, t \in R$ nonzero. Then $t f_1 = s g_1$ in $R[x]$. Both sides are an element of $R$ times a primitive polynomial, so $s = ut$ for a unit $u$ of $R$ by @prop:pring-content-primitive. Then $d/c = u$, and $f_1 = u g_1$.
:::

::: lean prop:pring-content-fraction
:::

::: example ex:pring-content-fraction (Clearing denominators)
Let $h = \tfrac12 x^2 - \tfrac13 x + \tfrac56$ in $\mathbb{Q}[x]$. Multiply by $6$ to get $3x^2 - 2x + 5$, which is primitive. So $h = \tfrac16 (3x^2 - 2x + 5)$. For $k = \tfrac43 x + 2$, multiply by $3$ to get $4x + 6 = 2(2x + 3)$, so $k = \tfrac23 (2x + 3)$.
:::

## Computing the content

Over $\mathbb{Z}$ the content is a gcd of the coefficients, computed one coefficient at a time with the Euclidean algorithm of F1.

::: algorithm alg:pring-content (Content and primitive part over the integers)
1. $c \gets 0$
2. for each coefficient $a_i$ of $f$
3. | $c \gets \gcd(c, \lvert a_i \rvert)$
4. if the leading coefficient of $f$ is negative
5. | $c \gets -c$
6. return $c$ and the polynomial with the coefficients $a_i / c$
:::

The first gcd is $\gcd(0, \lvert a_0 \rvert) = \lvert a_0 \rvert$, so the loop needs no special start. Each division in step 6 is exact. The package `zpoly` follows the steps:

```go file=examples/A4/zpoly/zpoly.go region=content
// Content returns the content of f: the gcd of its coefficients, with the
// sign of the leading coefficient, so that f = Content(f) PrimitivePart(f)
// and the primitive part has a positive leading coefficient. The content of
// the zero polynomial is 0.
func Content(f Poly) *big.Int {
    g := new(big.Int)
    for _, a := range f.c {
        g.GCD(nil, nil, g, new(big.Int).Abs(a))
    }
    if !f.IsZero() && f.Lead().Sign() < 0 {
        g.Neg(g)
    }
    return g
}

// PrimitivePart returns f / Content(f), and 0 for the zero polynomial.
func PrimitivePart(f Poly) Poly {
    if f.IsZero() {
        return Zero()
    }
    c := Content(f)
    d := make([]*big.Int, len(f.c))
    for i, a := range f.c {
        d[i] = new(big.Int).Quo(a, c) // exact: c divides each coefficient
    }
    return Poly{d}
}

// IsPrimitive reports whether the gcd of the coefficients of f is 1.
func IsPrimitive(f Poly) bool { return Content(f).CmpAbs(big.NewInt(1)) == 0 }
```

::: check chk:pring-content
1. Find the content and the primitive part of $15x^3 - 25x + 10$ and of $-8x^2 - 12$ in $\mathbb{Z}[x]$.
2. Write $\tfrac23 x^2 + \tfrac49 x - 2$ as $c f_1$ with $c \in \mathbb{Q}$ and $f_1$ primitive in $\mathbb{Z}[x]$.
3. Is $2x + 4$ primitive in $\mathbb{Q}[x]$? In $\mathbb{Z}[x]$?
:::
