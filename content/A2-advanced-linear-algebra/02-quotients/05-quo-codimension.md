---
title: Codimension
---

The dimension of $V/W$ measures how much of $V$ lies outside $W$. It has a name of its own, because it can be finite when $V$ and $W$ are infinite-dimensional.

::: definition def:quo-codimension (Codimension)
The **codimension** of a subspace $W$ of $V$ is $\operatorname{codim} W = \dim V/W$.
:::

::: lean def:quo-codimension
:::

When $V$ is finite-dimensional, @thm:quo-dimension gives $\operatorname{codim} W = \dim V - \dim W$. A line in $\mathbb{R}^3$ has codimension 2, a plane has codimension 1, and $\{0\}$ has codimension 3. The codimension counts the independent linear conditions that cut $W$ out of $V$, while the dimension counts the free parameters inside $W$.

## Finite codimension in infinite dimension

In an infinite-dimensional space the formula $\dim V - \dim W$ has no meaning, but the codimension can still be small.

::: example ex:quo-polys-vanishing (Polynomials with given values)
In $V = \mathbb{R}[x]$ let $W$ be the set of polynomials with $p(1) = p(2) = p(3) = 0$. The map $p \mapsto (p(1), p(2), p(3))$ from $V$ to $\mathbb{R}^3$ is linear, its kernel is $W$, and it is onto. The polynomial $(x - 2)(x - 3)/2$ goes to $(1, 0, 0)$, and in the same way polynomials of degree 2 give $(0, 1, 0)$ and $(0, 0, 1)$. So $V/W \cong \mathbb{R}^3$, and $\operatorname{codim} W = 3$, although $W$ is infinite-dimensional.
:::

The example generalizes. If $W$ is the kernel of a linear map onto $F^k$, then $\operatorname{codim} W = k$ by @thm:quo-first-isomorphism. Conversely, a subspace of codimension $k$ is the kernel of the map $V \to V/W \cong F^k$. So the subspaces of codimension $k$ are exactly the solution sets of $k$ independent linear equations, in any dimension.

## Polynomials modulo a polynomial

Let $p$ be a polynomial of degree $d \geq 1$ over $F$, and let $(p)$ be the set of its multiples $p g$, $g \in F[x]$. It is a subspace of $F[x]$. Division with remainder writes each $a$ in $F[x]$ as $a = p g + r$ with $\deg r < d$, and the remainder $r$ is unique.

::: proposition prop:quo-polys-mod-p (Polynomials modulo p)
The cosets $1 + (p), x + (p), \dots, x^{d-1} + (p)$ form a basis of $F[x]/(p)$. So $\operatorname{codim} (p) = \deg p$.
:::

::: proof
The coset $a + (p)$ equals $r + (p)$, where $r$ is the remainder of $a$, so the cosets of $1, x, \dots, x^{d-1}$ span. If $\sum_{i<d} c_i x^i$ lies in $(p)$, it is a multiple of $p$ of degree less than $d$, so it is 0 and all $c_i$ are 0.
:::

::: lean prop:quo-polys-mod-p
:::

The remainder is the normal form of $a$ modulo $(p)$: it plays the part of @alg:quo-normal-form. The Go code removes the top term of $a$ with a multiple of $p$ until the degree is less than $d$. The coefficients are stored from the constant term up, and `inv` is the inverse of the leading coefficient of $p$.

```go file=examples/A2/quotient/quotient.go region=polyrem
for k := len(r) - 1; k >= d; k-- {
    if f.IsZero(r[k]) {
        continue
    }
    c := f.Neg(f.Mul(r[k], inv)) // subtract (r_k / p_d) x^(k-d) p
    for i := 0; i <= d; i++ {
        r[k-d+i] = f.Add(r[k-d+i], f.Mul(c, p[i]))
    }
}
```

For $p = x^2 + 1$ over $\mathbb{R}$, the quotient has the basis $1 + (p)$, $x + (p)$, and $x^2 + (p) = -1 + (p)$. Products of cosets are also well defined here, since $(p)$ is closed under multiplication by any polynomial, and $\mathbb{R}[x]/(x^2 + 1)$ is a copy of $\mathbb{C}$ with $x + (p)$ as $i$. Chapter 5 uses $F[x]/(p)$ with $p$ the minimal polynomial of an operator. Over $\mathbb{F}_2$, the quotient by $x^2 + x + 1$ is the field with four elements of @exr:fld-four-elements, with $x + (x^2 + x + 1)$ as $a$.

## Hyperplanes and chains

A subspace of codimension 1 is a [[hyperplane>|hyperplane]] through 0. By the argument above, these are exactly the kernels of the nonzero linear maps $V \to F$, in any dimension. Chapter 3 studies these maps, the linear functionals, and shows that a hyperplane fixes its functional up to a nonzero factor.

Codimension adds along a chain of subspaces. If $U \subseteq W \subseteq V$, then @thm:quo-third-isomorphism gives $(V/U)/(W/U) \cong V/W$, and so
$$ \operatorname{codim}_V U = \operatorname{codim}_V W + \operatorname{codim}_W U . $$ {#eq:quo-codim-add}
Here $\operatorname{codim}_V U$ is the codimension of $U$ in $V$. The basis of @thm:quo-dimension shows that $\dim X = \dim Y + \dim X/Y$ for each subspace $Y$ of a space $X$, as cardinals. Apply it to $X = V/U$ and $Y = W/U$, which has the dimension $\operatorname{codim}_W U$.

::: check chk:quo-codimension
1. What is the codimension of the set of polynomials $p$ in $\mathbb{R}[x]$ with $p(0) = p'(0) = 0$?
2. Find the remainder of $x^4 + x + 1$ modulo $x^2 + 1$ over $\mathbb{R}$, and write $x^4 + x + 1 + (x^2 + 1)$ in the basis of @prop:quo-polys-mod-p.
:::
