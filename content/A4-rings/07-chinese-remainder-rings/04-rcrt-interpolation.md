---
title: Interpolation
---

The school volumes find a polynomial through given points (S17), and A2, Chapter 3 builds the Lagrange basis for it (@def:dual-lagrange-basis). This section shows that interpolation is the Chinese remainder theorem in the ring $F[x]$. The remainder of $f$ modulo $x - a$ is the value $f(a)$, so a system of remainders is a list of values. The ideals $(x - a)^m$ give more: they fix the values of the derivatives too.

## Lagrange interpolation

Let $F$ be a field, and let $a_0, a_1, \dots, a_n$ be distinct elements of $F$. The ideals $(x - a_i)$ are pairwise coprime by @ex:rcrt-coprime-poly, and their product is $(m)$ with
$$ m = (x - a_0)(x - a_1) \cdots (x - a_n) . $$
By @prop:pring-factor-theorem, evaluation at $a_i$ gives $F[x]/(x - a_i) \cong F$, and the class of $f$ goes to $f(a_i)$. So @thm:rcrt-crt gives an isomorphism
$$ F[x]/(m) \;\cong\; F^{n+1}, \qquad f \mapsto (f(a_0), f(a_1), \dots, f(a_n)) . $$ {#eq:rcrt-values}
Division by $m$ (@thm:pring-division) gives each class modulo $m$ exactly one representative that is $0$ or has degree at most $n$. Together these two facts give the theorem.

::: theorem thm:rcrt-interpolation (Interpolation)
Let $F$ be a field, let $a_0, \dots, a_n$ be distinct elements of $F$, and let $b_0, \dots, b_n$ be any elements of $F$. There is exactly one polynomial $f$ in $F[x]$ that is $0$ or has degree at most $n$, with $f(a_i) = b_i$ for each $i$. It is
$$ f = \sum_{i=0}^{n} b_i \, l_i, \qquad l_i = \prod_{j \neq i} \frac{x - a_j}{a_i - a_j} . $$
:::

::: proof
By @eq:rcrt-values there is a class modulo $m$ whose values are $b_0, \dots, b_n$, and only one. Its remainder on division by $m$ is the unique $f$ of degree at most $n$ in the class. Two polynomials of degree at most $n$ with the same values lie in the same class, since their difference has the $n + 1$ roots $a_i$ and so is a multiple of $m$ (@thm:pring-roots). Its degree is at most $n$, so it is $0$.

For the formula, follow the proof of @thm:rcrt-crt. The element $e_i$ must lie in the product of the ideals $(x - a_j)$ for $j \neq i$, and it must be $1$ modulo $x - a_i$. The polynomial $l_i$ is a multiple of each $x - a_j$ with $j \neq i$, and $l_i(a_i) = 1$. So $e_i = l_i$ works, and $f = \sum b_i l_i$ has the values $b_i$. Each $l_i$ has degree $n$, so $f$ is $0$ or has degree at most $n$.
:::

::: lean thm:rcrt-interpolation
:::

The $l_i$ are the Lagrange basis of A2, and the theorem is @prop:dual-lagrange. The equations @eq:rcrt-idempotents become the identities
$$ l_i \, l_j \equiv 0 \ (i \neq j), \qquad l_i^2 \equiv l_i, \qquad l_0 + l_1 + \dots + l_n \equiv 1 \pmod m . $$
The last one is an equation of polynomials, not only a congruence. Both sides have degree at most $n$ and the same values at the $n + 1$ nodes.

::: example ex:rcrt-three-points (Three points)
Find the $f$ in $\mathbb{Q}[x]$ of degree at most $2$ with $f(0) = 1$, $f(1) = 3$ and $f(3) = 2$. The Lagrange basis for the nodes $0$, $1$, $3$ is
$$ l_0 = \frac{(x - 1)(x - 3)}{3}, \qquad l_1 = -\frac{x(x - 3)}{2}, \qquad l_2 = \frac{x(x - 1)}{6} . $$
So
$$ f = l_0 + 3 l_1 + 2 l_2 = \frac{-5x^2 + 17x + 6}{6} . $$
Check: $f(1) = 18/6 = 3$ and $f(3) = 12/6 = 2$.
:::

@fig:rcrt-interpolation draws the three basis polynomials and their combination.

::: figure fig:rcrt-interpolation {fig=a4-rcrt-interpolation width=0.95}
(a) The Lagrange basis polynomials $l_0$, $l_1$ and $l_2$ for the nodes $0$, $1$ and $3$. Each has the value $1$ at its own node, marked with a point, and the value $0$ at the other two nodes. (b) The polynomial $f = l_0 + 3 l_1 + 2 l_2$ through the points $(0, 1)$, $(1, 3)$ and $(3, 2)$.
:::

Over the finite field $\mathbb{F}_p$ the same method works for at most $p$ nodes, since the nodes must be distinct elements of $\mathbb{F}_p$. Over a ring that is not a field it can fail. In $\mathbb{Z}[x]$ the ideals $(x)$ and $(x - 2)$ are not coprime (@ex:rcrt-coprime-poly), and indeed the polynomial with $f(0) = 0$ and $f(2) = 1$ is $x/2$, which is not in $\mathbb{Z}[x]$.

::: algorithm alg:rcrt-polynomials (Interpolation over a prime field)
1. $m \gets (x - a_0)(x - a_1) \cdots (x - a_n)$, $f \gets 0$
2. for $i = 0, \dots, n$
3. | $m_i \gets m / (x - a_i)$, by division with remainder
4. | $v \gets m_i(a_i)$; if $v = 0$, stop: two nodes are equal
5. | $e_i \gets v^{-1} m_i$
6. | $f \gets f + b_i e_i$
7. return $f$
:::

Step 3 replaces the product $\prod_{j \neq i}(x - a_j)$ by one division, and step 5 scales it so that its value at $a_i$ is $1$. The package `crt` uses the package `fpoly` of Chapter 2 for the polynomials over $\mathbb{F}_p$:

```go file=examples/A4/crt/crt.go region=polynomials
m := fpoly.New(p, 1) // m = (x - a_0)(x - a_1) ... (x - a_n)
for _, a := range xs {
    m = m.Mul(fpoly.New(p, -a, 1))
}
f := fpoly.Zero(p)
for i, a := range xs {
    mi, r := m.DivMod(fpoly.New(p, -a, 1)) // m_i = m / (x - a_i)
    if !r.IsZero() {
        panic("crt: impossible remainder")
    }
    v := mi.Eval(a) // m_i(a_i), not 0 when the nodes are distinct
    if v == 0 {
        panic("crt: two nodes are equal modulo p")
    }
    e := mi.Scale(fpoly.InvMod(v, p)) // e_i(a_i) = 1, e_i(a_j) = 0
    f = f.Add(e.Scale(ys[i]))
}
return f
```

## Hermite interpolation

Now replace $x - a$ by a power $(x - a)^m$. Write $f$ in powers of $x - a$, by putting $x = (x - a) + a$ and expanding:
$$ f = c_0 + c_1 (x - a) + c_2 (x - a)^2 + \cdots . $$
Then $f \bmod (x - a)^m$ is $c_0 + c_1(x - a) + \dots + c_{m-1}(x - a)^{m-1}$. For $F = \mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$, differentiate $j$ times and put $x = a$ to get $f^{(j)}(a) = j! \, c_j$. So the class of $f$ modulo $(x - a)^m$ is fixed by the values $f(a), f'(a), \dots, f^{(m-1)}(a)$, and any values can occur.

::: corollary cor:rcrt-hermite (Hermite interpolation)
Let $F$ be $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$. Let $a_1, \dots, a_k$ be distinct elements of $F$, and let $m_1, \dots, m_k \geq 1$ with $N = m_1 + \dots + m_k$. For any values $b_{ij}$ in $F$ there is exactly one polynomial $f$ that is $0$ or has degree less than $N$, with
$$ f^{(j)}(a_i) = b_{ij} \qquad \text{for } 1 \leq i \leq k \text{ and } 0 \leq j < m_i . $$
:::

::: proof
The ideals $(x - a_i)$ are pairwise coprime, so the ideals $(x - a_i)^{m_i}$ are pairwise coprime by @lem:rcrt-coprime-product. Their product is $(h)$ with $h = \prod (x - a_i)^{m_i}$, of degree $N$. By @thm:rcrt-crt,
$$ F[x]/(h) \cong F[x]/(x - a_1)^{m_1} \times \dots \times F[x]/(x - a_k)^{m_k} . $$
By the remark before the corollary, the values $b_{ij}$ fix one class in each factor. So they fix one class modulo $h$, and its remainder on division by $h$ is the unique $f$ of degree less than $N$.
:::

For one point the corollary is Taylor's formula for polynomials. For $m_i = 1$ it is @thm:rcrt-interpolation.

::: example ex:rcrt-hermite (Values and slopes at two points)
Find the $f$ of degree at most $3$ with $f(0) = 0$, $f'(0) = 1$, $f(1) = 1$ and $f'(1) = 0$. The first two conditions say $f \equiv x \pmod{x^2}$, so $f = x + x^2 (c + dx)$. Then $f(1) = 1 + c + d = 1$ and $f'(1) = 1 + 2(c + d) + d = 0$. So $d = -1$, $c = 1$, and
$$ f = x + x^2 - x^3 . $$
@fig:rcrt-hermite shows the graph with its two tangent lines.
:::

::: figure fig:rcrt-hermite {fig=a4-rcrt-hermite width=0.7}
The cubic $f = x + x^2 - x^3$ with $f(0) = 0$ and $f'(0) = 1$, and with $f(1) = 1$ and $f'(1) = 0$. The short lines are the tangents at $0$ and at $1$, with slopes $1$ and $0$.
:::

::: check chk:rcrt-interpolation
1. Find the $f$ in $\mathbb{Q}[x]$ of degree at most $2$ with $f(-1) = 4$, $f(0) = 1$ and $f(1) = 0$.
2. Find the polynomial $f$ of degree at most $2$ over $\mathbb{F}_5$ with $f(1) = 1$, $f(2) = 0$ and $f(3) = 0$.
3. Find the $f$ of degree at most $2$ with $f(0) = 1$, $f'(0) = 2$ and $f(1) = 0$.
:::
