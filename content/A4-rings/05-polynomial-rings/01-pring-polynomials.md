---
title: Polynomial rings
---

Chapter 1 met the ring $R[x]$ of polynomials with coefficients in a commutative ring $R$, with the product rule @eq:rng-poly-product. This section makes the definition exact, and it studies the degree, the units and the homomorphisms out of $R[x]$. In this chapter every ring is commutative, with $1$.

## Polynomials as sequences

What is the letter $x$? In school it stands for a number. But over $\mathbb{F}_p$ the polynomial $x^p - x$ is zero at every point, by Fermat's little theorem (@cor:idom-fermat), and we do not want $x^p - x$ to be the zero polynomial. So a polynomial is not a function. It is its list of coefficients.

::: definition def:pring-polynomial-ring (Polynomial ring)
Let $R$ be a commutative ring. The **polynomial ring** $R[x]$ is the set of the sequences $(a_0, a_1, a_2, \dots)$ of elements of $R$ with only finitely many $a_i \neq 0$. The sum is taken term by term. The product of $(a_i)$ and $(b_j)$ is $(c_k)$ with
$$ c_k = \sum_{i + j = k} a_i b_j = a_0 b_k + a_1 b_{k-1} + \dots + a_k b_0 . $$
:::

::: lean def:pring-polynomial-ring
:::

The ring axioms are a direct check. The sum of each $c_k$ is finite, and at most finitely many $c_k$ are nonzero. The zero is $(0, 0, \dots)$ and the identity is $(1, 0, 0, \dots)$. For associativity, the coefficient of index $k$ in both $(fg)h$ and $f(gh)$ is the sum of $a_i b_j c_l$ over $i + j + l = k$. The product is commutative since $R$ is.

Let $x = (0, 1, 0, 0, \dots)$. The product rule gives $x^n = (0, \dots, 0, 1, 0, \dots)$ with the $1$ at index $n$. Identify $a$ in $R$ with $(a, 0, 0, \dots)$, as Chapter 1 did. Then
$$ (a_0, a_1, \dots, a_m, 0, \dots) = a_0 + a_1 x + \dots + a_m x^m , $$
and we are back to the usual notation. Two polynomials are equal exactly when they have the same coefficients. The product of the definition is the rule @eq:rng-poly-product. @fig:pring-coefficients shows it as a table.

::: figure fig:pring-coefficients {fig=a4-pring-coefficients width=0.85}
The product $(1 + 2x + 3x^2)(4 + 5x)$. Left: the coefficients of the first factor along the top and of the second factor down the side, and each cell holds the product of its row and its column. Right: the sums over the slanting bands between the dashed lines give the coefficients $4, 13, 22, 15$ of the product.
:::

::: example ex:pring-coefficients (A product by the table)
In $\mathbb{Z}[x]$, $(1 + 2x + 3x^2)(4 + 5x)$ has the coefficients
$$ c_0 = 1 \cdot 4 = 4, \quad c_1 = 1 \cdot 5 + 2 \cdot 4 = 13, \quad c_2 = 2 \cdot 5 + 3 \cdot 4 = 22, \quad c_3 = 3 \cdot 5 = 15 . $$
In $(\mathbb{Z}/6)[x]$ the same product is $4 + x + 4x^2 + 3x^3$. In $(\mathbb{Z}/5)[x]$ it is $4 + 3x + 2x^2$, and the degree drops, since the leading coefficient $15$ is $0$ modulo $5$.
:::

The package `zpoly` stores a polynomial over $\mathbb{Z}$ as its slice of coefficients, the constant term first. The coefficients are integers of the package `math/big`, so no product overflows. The product is the double loop of the definition:

```go file=examples/A4/zpoly/zpoly.go region=mul
// Mul returns f g. The coefficient of x^k in f g is the sum of a_i b_j over
// i + j = k, the convolution of the two rows of coefficients.
func (f Poly) Mul(g Poly) Poly {
    if f.IsZero() || g.IsZero() {
        return Zero()
    }
    c := make([]*big.Int, len(f.c)+len(g.c)-1)
    for k := range c {
        c[k] = new(big.Int)
    }
    t := new(big.Int)
    for i, a := range f.c {
        for j, b := range g.c {
            c[i+j].Add(c[i+j], t.Mul(a, b))
        }
    }
    return Poly{trim(c)}
}
```

## Degree and units

The degree of a nonzero polynomial $f = a_0 + \dots + a_m x^m$ with $a_m \neq 0$ is $m$, and $a_m$ is its leading coefficient. A polynomial is monic when its leading coefficient is $1$. We give the zero polynomial no degree. The package uses $-1$ for it.

::: proposition prop:pring-degree (The degree of a sum and a product)
Let $f$ and $g$ be nonzero polynomials in $R[x]$ with leading coefficients $a$ and $b$.

1. If $f + g \neq 0$, then $\deg(f + g) \leq \max(\deg f, \deg g)$.
2. If $fg \neq 0$, then $\deg(fg) \leq \deg f + \deg g$. The coefficient of $x^{\deg f + \deg g}$ in $fg$ is $ab$.
3. If $ab \neq 0$, then $\deg(fg) = \deg f + \deg g$. This holds for all nonzero $f$ and $g$ when $R$ is a domain, and then $R[x]$ is a domain.
:::

::: proof
Let $m = \deg f$ and $n = \deg g$. Every coefficient of index above $\max(m, n)$ is zero in $f$ and in $g$, so it is zero in $f + g$. In the product, $c_k$ is a sum of terms $a_i b_j$ with $i + j = k$. For $k > m + n$, each term has $i > m$ or $j > n$, so it is zero. For $k = m + n$, the only term that can be nonzero is $a_m b_n = ab$. This gives parts 1 and 2. Part 3 follows from part 2. In a domain, $ab \neq 0$ for $a \neq 0$ and $b \neq 0$, so $fg \neq 0$.
:::

::: lean prop:pring-degree
:::

Over a ring with zero divisors the degree can drop: in $(\mathbb{Z}/6)[x]$, $(2x + 1)(3x + 1) = 6x^2 + 5x + 1 = 5x + 1$.

::: proposition prop:pring-units (The units of a polynomial ring)
Let $R$ be a domain. Then the units of $R[x]$ are the constant polynomials $a$ with $a \in R^{\times}$. So $R[x]^{\times} = R^{\times}$.
:::

::: proof
A unit $a$ of $R$ is a unit of $R[x]$, with the same inverse. Conversely, let $fg = 1$ in $R[x]$. Then $f \neq 0$ and $g \neq 0$, and @prop:pring-degree gives $\deg f + \deg g = \deg 1 = 0$. So $f = a$ and $g = b$ are constants, and $ab = 1$ in $R$.
:::

::: lean prop:pring-units
:::

So the units of $\mathbb{Z}[x]$ are $\pm 1$, and the units of $F[x]$ are the nonzero constants, as in A2. The domain is needed: Chapter 1 found $(2x + 1)^2 = 1$ in $(\mathbb{Z}/4)[x]$. @exr:pring-nilpotent-units finds all the units of $R[x]$ for every commutative ring $R$.

## Maps out of a polynomial ring

A homomorphism out of $R[x]$ is fixed by what it does on $R$ and by the image of $x$. And every choice of the image of $x$ is allowed.

::: proposition prop:pring-universal (The universal property of R[x])
Let $\varphi : R \to S$ be a homomorphism of commutative rings, and let $s \in S$. There is exactly one ring homomorphism $\Phi : R[x] \to S$ with $\Phi(a) = \varphi(a)$ for $a \in R$ and $\Phi(x) = s$. It is
$$ \Phi(a_0 + a_1 x + \dots + a_m x^m) = \varphi(a_0) + \varphi(a_1) s + \dots + \varphi(a_m) s^m . $$
:::

::: proof
A homomorphism $\Phi$ with the two properties has $\Phi(a_i x^i) = \Phi(a_i)\Phi(x)^i = \varphi(a_i) s^i$, and it respects sums. So it must be given by the formula, and there is at most one. Now define $\Phi$ by the formula. It respects sums, and $\Phi(1) = \varphi(1) = 1$. For the product of $f = \sum a_i x^i$ and $g = \sum b_j x^j$,
$$ \Phi(f)\Phi(g) = \sum_{i, j} \varphi(a_i)\varphi(b_j) s^{i + j} = \sum_k \Big( \sum_{i + j = k} \varphi(a_i b_j) \Big) s^k = \Phi(fg) . $$
The first step uses $s^i \varphi(b_j) = \varphi(b_j) s^i$, so it needs $S$ to be commutative.
:::

::: lean prop:pring-universal
:::

We write $f(s)$ for $\Phi(f)$ when $\varphi$ is clear. The proposition gives most of the homomorphisms of this volume.

::: example ex:pring-universal (Maps defined by the value of x)
1. For $c \in R$, the map $R[x] \to R$, $f \mapsto f(c)$, is evaluation at $c$ (Chapter 1). Here $S = R$, $\varphi$ is the identity, and $s = c$.
2. Reduction modulo a prime $p$ is the map $\mathbb{Z}[x] \to \mathbb{F}_p[x]$ that reduces each coefficient. Here $\varphi : \mathbb{Z} \to \mathbb{F}_p[x]$ is reduction, and $s = x$. We write $\bar f$ for the image of $f$. @sec:pring-gauss-lemma uses this map.
3. The map $f(x) \mapsto f(x + 1)$ from $R[x]$ to $R[x]$ comes from $s = x + 1$. The map $f(x) \mapsto f(x - 1)$ undoes it, so it is an automorphism of $R[x]$. Chapter 6 uses it to test polynomials for irreducibility.
4. The map $\mathbb{Z}[x] \to \mathbb{C}$ with $x \mapsto i$ has the image $\mathbb{Z}[i]$. Its kernel is $(x^2 + 1)$, so $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$ by the first isomorphism theorem (@thm:rquo-first-isomorphism).
:::

::: check chk:pring-polynomials
1. Compute $(2 + x + 3x^2)(1 + 4x)$ in $\mathbb{Z}[x]$, in $(\mathbb{Z}/6)[x]$ and in $(\mathbb{Z}/3)[x]$, and give the degree of each product.
2. Find a polynomial of degree $1$ in $(\mathbb{Z}/9)[x]$ that is a unit.
3. Let $\Phi : \mathbb{Q}[x] \to \mathbb{R}$ send $x$ to $\sqrt 2$. Is $x^2 - 2$ in the kernel? Is $x - 2$?
:::
