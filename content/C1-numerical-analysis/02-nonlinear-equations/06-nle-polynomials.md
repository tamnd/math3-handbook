---
title: Roots of polynomials
---

A polynomial $p(x) = a_0 + a_1 x + \dots + a_n x^n$ of degree $n$ has $n$ roots in $\mathbb{C}$, counted with multiplicity. Newton's method finds one root at a time. It needs $p$ and $p'$ at each point, and the roots found must be removed so that the next run finds a new one. This section does both with Horner's method of Chapter 1.

## Newton's method with Horner's method

Differentiate the recurrence $q_n = a_n$, $q_i = x q_{i + 1} + a_i$ of @def:flp-horner with respect to $x$. With $d_i = q_i'$ we get
$$ d_n = 0 , \qquad d_i = x \, d_{i + 1} + q_{i + 1} \quad (i = n - 1, \dots, 0) , $$ {#eq:nle-horner-deriv}
and $d_0 = p'(x)$. One loop gives both values in $4n$ operations:

```go file=examples/C1/roots/newton.go region=horner-deriv
n := len(a) - 1
p = a[n]
for i := n - 1; i >= 0; i-- {
    dp = float64(dp*x) + p // float64(): no fused multiply-add
    p = float64(p*x) + a[i]
}
return p, dp
```

For $p(x) = x^4 - x^3 - 3x^2 + 5x - 2 = (x - 1)^3 (x + 2)$ at $x = 2$ it returns $p(2) = 4$ and $p'(2) = 13$. When the loop runs at a point $c$, the numbers $q_1, \dots, q_n$ are the coefficients of the quotient of $p$ by $x - c$, as in @ex:flp-horner-hand.

## Deflation

Let $r$ be a computed root. Deflation divides $p$ by $x - r$ and continues with the quotient $b_0 + b_1 x + \dots + b_{n - 1} x^{n - 1}$. Two recurrences compute it:
$$ \text{forward: } b_{n - 1} = a_n , \; b_{i - 1} = a_i + r b_i ; \qquad \text{backward: } b_0 = -\frac{a_0}{r} , \; b_i = \frac{b_{i - 1} - a_i}{r} . $$ {#eq:nle-deflate}
Both are exact if $r$ is a root, and they differ when it is not. Forward deflation drops the remainder $a_0 + r b_0$, and backward deflation drops the leading coefficient. For $p$ above and $r = 1$ both give $x^3 - 3x + 2$.

The order matters. Take the polynomial with the 14 roots $2^{-1}, \dots, 2^{-14}$, find each root by Newton's method on the deflated polynomial, and deflate forwards. The Go example prints the relative errors of the first eight roots found, with the small roots first and then with the large roots first:

```text
[3e-16 3e-16 9e-16 1e-15 2e-15 3e-15 4e-15 3e-15]
[0e+00 1e-16 1e-12 4e-09 4e-06 2e-03 2e-01 2e+00]
```

With the large roots first each root loses about three more digits than the one before, as @fig:nle-deflation shows. A Go test also checks that backward deflation with the large roots first is stable. The rule of G. Peters and J. Wilkinson: deflate forwards in increasing order of size, or backwards in decreasing order [@peterswilkinson1971]. For a polynomial with positive real roots, Newton's method from $x_0 = 0$ converges to the smallest root, so it gives the stable order for forward deflation.

::: figure fig:nle-deflation {fig=c1-nle-deflation width=0.85}
The relative errors of the roots $2^{-k}$ of a polynomial of degree 14, found one at a time with forward deflation. Small roots first (solid): every error is below $10^{-14}$. Large roots first (dashed): $1.4 \cdot 10^{-12}$ at $k = 3$, $2.5 \cdot 10^{-3}$ at $k = 6$, and above $0.1$ from $k = 7$ on.
:::

Each root of a deflated polynomial should be refined by a few Newton steps on the original $p$, which removes most of the error that deflation adds.

## The condition of a root

By @eq:flp-root-shift a change $\Delta a_k$ moves a simple root $r$ by about $-\Delta a_k \, r^k / p'(r)$. A root with a small $p'(r)$ is ill conditioned, and a double root is the extreme case: the roots of $(x - 1)^2 - \varepsilon$ are $1 \pm \sqrt{\varepsilon}$, so a change of $10^{-16}$ in $a_0$ moves them by $10^{-8}$. No method can do better than the condition allows, which is why @fig:nle-multiple-root stops near $u^{1/3}$.

## Roots as eigenvalues

The roots of $p(x) = x^n + a_{n - 1} x^{n - 1} + \dots + a_0$ are the eigenvalues of its [[companion-matrix|companion matrix]], which has ones below the diagonal, the entries $-a_0, \dots, -a_{n - 1}$ in its last column and zeros elsewhere. Chapter 9 computes all eigenvalues of a matrix at once with the QR algorithm, and this is how many libraries find all roots of a polynomial. It costs $O(n^3)$ operations, against $O(n^2)$ for Newton's method with deflation, but needs no starting points and finds the complex roots too.

A non-example: Newton's method with a real start cannot find a complex root. For $x^2 + 1$ every real start gives real points, which wander and never converge.

::: pitfall pit:nle-polish
Do not keep the roots of the deflated polynomials as they are. Polish each one by Newton's method on the original polynomial, or the errors of the early roots pass into the later ones.
:::

::: check chk:nle-polynomials
1. Compute $p(1)$ and $p'(1)$ for $p(x) = x^3 - 2x - 5$ by @eq:nle-horner-deriv.
2. Deflate $x^3 - 6x^2 + 11x - 6$ by the root $1$ forwards and backwards.
3. Write the companion matrix of $x^2 - 3x + 2$ and check that its eigenvalues are 1 and 2.
:::
