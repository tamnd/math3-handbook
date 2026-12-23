---
title: Newton's form and divided differences
---

A table of measurements grows one value at a time. When a value $f_{n + 1}$ at a new node $x_{n + 1}$ arrives, the interpolant $p_{n + 1}$ differs from $p_n$ by a polynomial that vanishes at $x_0, \dots, x_n$, so
$$ p_{n + 1}(x) = p_n(x) + c \, (x - x_0) \cdots (x - x_n) $$
for one number $c$. Newton's form builds $p_n$ from such corrections, and the numbers $c$ are divided differences.

## Divided differences

::: definition def:itp-divided-difference (Divided difference)
Let $x_0, \dots, x_k$ be distinct and $f$ a function defined at them. The **divided difference** $f[x_0, \dots, x_k]$ is the coefficient of $x^{k}$ in the polynomial $p \in \mathcal{P}_k$ that interpolates $f$ at $x_0, \dots, x_k$.
:::

::: lean def:itp-divided-difference
:::

So $f[x_0] = f(x_0)$, and $f[x_0, x_1] = (f(x_1) - f(x_0))/(x_1 - x_0)$ is the slope of the chord. The interpolant does not depend on the order of the nodes, so neither does $f[x_0, \dots, x_k]$.

::: proposition prop:itp-divided-symmetric (Symmetry and recurrence)
The divided difference $f[x_0, \dots, x_k]$ is a symmetric function of $x_0, \dots, x_k$, and for $k \ge 1$
$$ f[x_0, \dots, x_k] = \frac{f[x_1, \dots, x_k] - f[x_0, \dots, x_{k - 1}]}{x_k - x_0} . $$ {#eq:itp-divided-rec}
:::

::: proof
Symmetry was noted above. Let $q_0$ interpolate $f$ at $x_0, \dots, x_{k - 1}$ and $q_1$ at $x_1, \dots, x_k$, both in $\mathcal{P}_{k - 1}$. The polynomial
$$ q(x) = \frac{(x - x_0) q_1(x) - (x - x_k) q_0(x)}{x_k - x_0} $$
is in $\mathcal{P}_k$. It takes the value $f(x_0)$ at $x_0$ and $f(x_k)$ at $x_k$, and at $x_i$ with $0 < i < k$ it gives $\bigl( (x_i - x_0) - (x_i - x_k) \bigr) f(x_i)/(x_k - x_0) = f(x_i)$. So $q$ is the interpolant at $x_0, \dots, x_k$, and its coefficient of $x^k$ is the right side of @eq:itp-divided-rec.
:::

::: lean prop:itp-divided-symmetric
:::

## Newton's form

::: proposition prop:itp-newton (Newton's form) {lean="none: Mathlib has Lagrange interpolation, but not divided differences"}
The polynomial $p_n \in \mathcal{P}_n$ that interpolates $f$ at the distinct nodes $x_0, \dots, x_n$ is
$$ p_n(x) = \sum_{k = 0}^{n} f[x_0, \dots, x_k] \prod_{i = 0}^{k - 1} (x - x_i) . $$ {#eq:itp-newton}
This expression is the **Newton form** of $p_n$.
:::

::: proof
For $k \ge 1$ the difference $p_k - p_{k - 1}$ is in $\mathcal{P}_k$ and vanishes at $x_0, \dots, x_{k - 1}$. So it is $c_k \prod_{i < k} (x - x_i)$, and comparing the coefficients of $x^{k}$ gives $c_k = f[x_0, \dots, x_k]$. Add these differences to $p_0 = f(x_0)$.
:::

The recurrence @eq:itp-divided-rec fills a triangular table column by column, as in @fig:itp-divided-table. Its top edge gives the coefficients of @eq:itp-newton.

::: example ex:itp-table (A divided difference table)
For the nodes $0, 1, 3, 4$ and the values $1, 3, 1, 5$ the first differences are $2, -1, 4$. Then $f[0, 1, 3] = (-1 - 2)/3 = -1$, $f[1, 3, 4] = (4 + 1)/3 = 5/3$ and $f[0, 1, 3, 4] = (5/3 + 1)/4 = 2/3$. So
$$ p(x) = 1 + 2x - x(x - 1) + \tfrac{2}{3} x(x - 1)(x - 3) , $$
and indeed $p(4) = 1 + 8 - 12 + 8 = 5$.
:::

::: figure fig:itp-divided-table {fig=c1-itp-divided-table width=0.9}
The divided difference table of @ex:itp-table. Each entry is made from the two entries to its left, by @eq:itp-divided-rec. The top edge $1, 2, -1, \frac{2}{3}$ (accent) holds the coefficients of Newton's form.
:::

The program keeps one column in place. It overwrites $c_i$ from the bottom, so that $c_{i - 1}$ still holds the old value when $c_i$ needs it; the table costs $n(n + 1)/2$ divisions. Newton's form is then evaluated by nested multiplication, as Horner's method (@def:flp-horner) evaluates the monomial form, in $n$ multiplications.

```go file=examples/C1/interp/interp.go region=divided
c := append([]float64(nil), f...)
n := len(x) - 1
for k := 1; k <= n; k++ { // column k of the table
    for i := n; i >= k; i-- {
        c[i] = (c[i] - c[i-1]) / (x[i] - x[i-k]) // f[x_(i-k), ..., x_i]
    }
}
return c
```

```go file=examples/C1/interp/interp.go region=newton-eval
n := len(c) - 1
p := c[n]
for k := n - 1; k >= 0; k-- {
    p = p*(t-x[k]) + c[k]
}
return p
```

The test of the package checks that this value agrees with the barycentric formula to about $10^{-13}$ on 13 Chebyshev points. A new node adds one new row to the table, at the cost of $O(n)$ operations.

## Divided differences and derivatives

::: theorem thm:itp-divided-mean (Divided differences and derivatives) {lean="none: Mathlib has no divided differences, and the proof needs Rolle's theorem n times"}
Let $f \in C^{n}[a, b]$ and let $x_0, \dots, x_n$ be distinct points of $[a, b]$. Then there is a $\xi$ between the least and the largest node with
$$ f[x_0, \dots, x_n] = \frac{f^{(n)}(\xi)}{n!} . $$
:::

::: proof
The function $g = f - p_n$ vanishes at the $n + 1$ nodes. By Rolle's theorem (@thm:rolle), $g'$ vanishes at $n$ points, one strictly between each pair of neighbouring nodes. Applying Rolle's theorem again $n - 1$ times gives a $\xi$ with $g^{(n)}(\xi) = 0$. Since $p_n^{(n)}$ is the constant $n! \, f[x_0, \dots, x_n]$, the claim follows.
:::

For $n = 1$ this is the mean value theorem. A non-example shows that $\xi$ depends on the nodes: for $f(x) = x^3$ and the nodes $0, 1, 2$ we get $f[0, 1] = 1$, $f[1, 2] = 7$ and $f[0, 1, 2] = 3$. This equals $f''(\xi)/2 = 3\xi$ for $\xi = 1$, but not $f''(0)/2 = 0$.

## Confluent nodes

Let $f \in C^{n}$. By @thm:itp-divided-mean, as the nodes $x_0, \dots, x_k$ all tend to one point $z$, $f[x_0, \dots, x_k]$ tends to $f^{(k)}(z)/k!$. So we define the divided difference with repeated nodes by continuity:
$$ f[\underbrace{z, \dots, z}_{k + 1}] = \frac{f^{(k)}(z)}{k!} , $$ {#eq:itp-confluent}
and use @eq:itp-divided-rec whenever the first and the last node of an entry differ. In particular $f[z, z] = f'(z)$. @sec:itp-hermite uses these confluent divided differences.

::: pitfall pit:itp-newton-order
The coefficients of Newton's form belong to one order of the nodes. Evaluate @eq:itp-newton with the nodes in the order of the table. For many nodes the order also changes the rounding errors. Equispaced nodes in increasing order give large coefficients; the barycentric formula avoids the question.
:::

::: check chk:itp-newton
1. Compute $f[1, 2, 4]$ for $f(x) = 1/x$.
2. Write Newton's form for the nodes $0, 1, 2$ and the values $1, 2, 5$.
3. For $f \in \mathcal{P}_{n - 1}$, what is $f[x_0, \dots, x_n]$?
:::
