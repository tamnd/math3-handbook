---
title: Interpolatory rules
---

N1 found the trapezoidal and Simpson rules by integrating a line and a parabola through values of $f$. The idea extends to any number of points: replace $f$ by its interpolating polynomial and integrate that exactly.

## Quadrature rules and their degree

Let $I(f) = \int_a^b f(x) \, dx$. A quadrature rule with $n$ nodes is a formula
$$ Q_n(f) = \sum_{j = 1}^{n} w_j \, f(x_j) $$ {#eq:qdr-rule}
with distinct nodes $x_j \in [a, b]$ and real weights $w_j$. Its error is $E(f) = I(f) - Q_n(f)$. Both $I$ and $Q_n$ are linear in $f$, so $E$ is linear.

::: definition def:qdr-degree-exactness (Degree of exactness)
A rule $Q_n$ is exact for $f$ if $Q_n(f) = I(f)$. The **degree of exactness** of $Q_n$ is the largest $d$ such that $Q_n$ is exact for every polynomial of degree at most $d$.
:::

::: lean def:qdr-degree-exactness
:::

By linearity, the degree is at least $d$ if and only if $Q_n$ is exact for $1, x, \dots, x^{d}$. The trapezoidal rule $\frac{b - a}{2}(f(a) + f(b))$ is exact for $1$ and $x$ but not for $x^{2}$, so its degree is 1. Simpson's rule has the degree 3, as N1 showed (@eq:num-simpson-panel). A non-example: the rule $f(0) + f(1)$ on $[0, 1]$ gives $2$ for $f = 1$, so it has no degree of exactness.

Given the nodes, the weights that make the degree as large as possible come from interpolation. Let $\ell_j$ be the Lagrange basis polynomials of the nodes, with $\ell_j(x_i) = \delta_{ij}$, and let $p = \sum_j f(x_j) \ell_j$ be the interpolant of degree at most $n - 1$. Then
$$ \int_a^b p(x) \, dx = \sum_{j = 1}^{n} f(x_j) \int_a^b \ell_j(x) \, dx . $$
The rule with the weights $w_j = \int_a^b \ell_j$ is the interpolatory rule of the nodes.

::: proposition prop:qdr-interpolatory (Interpolatory rules)
A rule with $n$ distinct nodes has degree of exactness at least $n - 1$ if and only if its weights are $w_j = \int_a^b \ell_j(x) \, dx$.
:::

::: proof
If the degree is at least $n - 1$, apply the rule to $\ell_j$, which has degree $n - 1$: $\int_a^b \ell_j = Q_n(\ell_j) = \sum_i w_i \ell_j(x_i) = w_j$. Conversely, let $w_j = \int \ell_j$ and let $q$ have degree at most $n - 1$. Then $q = \sum_j q(x_j) \ell_j$, since both sides interpolate $q$ at the $n$ nodes, so $Q_n(q) = \sum_j q(x_j) \int \ell_j = \int q$.
:::

::: lean prop:qdr-interpolatory
:::

The error of an interpolatory rule follows from the error of interpolation, @thm:itp-error: if $f \in C^{n}[a, b]$ and $\lvert f^{(n)} \rvert \le M_n$, then
$$ \lvert E(f) \rvert = \Bigl\lvert \int_a^b (f - p) \Bigr\rvert \le \frac{M_n}{n!} \int_a^b \lvert \ell(x) \rvert \, dx , $$ {#eq:qdr-interpolatory-error}
with the node polynomial $\ell(x) = \prod_j (x - x_j)$ of @def:itp-node-polynomial. @sec:qdr-peano gives sharper constants.

## Newton-Cotes formulas

::: definition def:qdr-newton-cotes (Newton-Cotes formulas)
Let $n \ge 1$ and $h = (b - a)/n$. The closed **Newton-Cotes formula** with $n + 1$ nodes is the interpolatory rule with the equally spaced nodes $a + jh$, $j = 0, \dots, n$. The open Newton-Cotes formula with $n - 1$ nodes is the interpolatory rule with the inner nodes $a + jh$, $j = 1, \dots, n - 1$.
:::

::: lean def:qdr-newton-cotes
:::

The substitution $x = a + th$ shows that the closed weights are $h \alpha_j$ with numbers $\alpha_j$ that depend only on $n$. They solve the moment equations $\sum_{j = 0}^{n} \alpha_j \, j^{k} = n^{k + 1}/(k + 1)$ for $k = 0, \dots, n$. The Go function sets up these equations in exact rational arithmetic with `math/big` and solves them by elimination, so the weights come out as fractions:

```go file=examples/C1/quad/quad.go region=newton-cotes
m := n + 1
A := make([][]*big.Rat, m) // the rows k = 0, ..., n of the system, with the right side in column m
for k := range A {
    A[k] = make([]*big.Rat, m+1)
    for j := 0; j < m; j++ {
        A[k][j] = new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(k)), nil))
    }
    nk := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(k+1)), nil)
    A[k][m] = new(big.Rat).SetFrac(nk, big.NewInt(int64(k+1)))
}
```

The first rules are:

| $n$ | $\alpha_0, \dots, \alpha_n$ | name | degree |
| --- | --- | --- | --- |
| 1 | $\frac{1}{2}, \frac{1}{2}$ | trapezoidal | 1 |
| 2 | $\frac{1}{3}, \frac{4}{3}, \frac{1}{3}$ | Simpson | 3 |
| 3 | $\frac{3}{8}, \frac{9}{8}, \frac{9}{8}, \frac{3}{8}$ | Simpson's $\frac{3}{8}$ | 3 |
| 4 | $\frac{14}{45}, \frac{64}{45}, \frac{8}{15}, \frac{64}{45}, \frac{14}{45}$ | Boole | 5 |

The degree is $n$ for odd $n$ and $n + 1$ for even $n$. The rule is symmetric about the midpoint $c$ of $[a, b]$, so for even $n$ it gives 0 for the odd function $(x - c)^{n + 1}$, as the integral does. Simpson's rule with three nodes has the same degree as the $\frac{3}{8}$ rule with four, so the even rules are the ones used. The simplest open rule is the midpoint rule $(b - a) f(\frac{a + b}{2})$, with $n = 2$.

## Negative weights

@fig:qdr-newton-cotes-weights shows the weights for $n = 2, \dots, 12$. Up to $n = 7$ they are positive. For $n = 8$ three weights are negative, $\alpha_2 = \alpha_6 = -\frac{3712}{14175}$ and $\alpha_4 = -\frac{3632}{2835}$, and from $n = 10$ on the weights alternate in sign and grow.

::: figure fig:qdr-newton-cotes-weights {fig=c1-qdr-newton-cotes-weights width=0.95}
The weights $\alpha_j/n$ of the closed Newton-Cotes rules on $[0, 1]$ for $n = 2$ to $12$, drawn as bars at the nodes $j/n$; in each row they sum to 1. Negative weights are in accent. They first appear for $n = 8$, and for $n = 12$ the largest weights are about $\pm 1.4$, so that the sum of their sizes is $7.5$.
:::

Why do negative weights hurt? If each value $f(x_j)$ has an error $\varepsilon_j$ with $\lvert \varepsilon_j \rvert \le \varepsilon$, from rounding or from measurement, the rule changes by $\sum_j w_j \varepsilon_j$, which can be as large as $\varepsilon \sum_j \lvert w_j \rvert$. For positive weights $\sum_j \lvert w_j \rvert = \sum_j w_j = b - a$, the smallest possible value. For $n = 12$ the factor is $7.5 (b - a)$, and it grows exponentially with $n$ [@davis1984]. The same sum appears in the error for a smooth $f$: if $q$ is any polynomial of degree at most $d$, the degree of the rule, then
$$ \lvert E(f) \rvert = \lvert E(f - q) \rvert \le \Bigl( b - a + \sum_j \lvert w_j \rvert \Bigr) \max_{[a, b]} \lvert f - q \rvert . $$ {#eq:qdr-lebesgue-bound}
With large weights a good polynomial approximation does not guarantee a small error. For Runge's function $1/(1 + 25 x^{2})$ on $[-1, 1]$, the differences $Q - I$ of the closed Newton-Cotes rules for $n = 2, 4, 8, 12, 16, 20$ are $0.81$, $-0.075$, $-0.25$, $-0.61$, $-1.8$ and $-5.9$. The rules diverge, as the equispaced interpolants of Chapter 3 do.

The cure is to keep the degree low and use many panels. The composite rules of N1, the trapezoidal rule $T_n$ and Simpson's rule $S_n$, apply a rule of fixed degree on each of $n$ small panels. Their weights are positive, and their errors fall like $h^{2}$ and $h^{4}$. @sec:qdr-euler-maclaurin shows how to raise the order of the trapezoidal rule without new weights. @sec:qdr-gauss shows how to raise the degree of a single rule while keeping all weights positive, by moving the nodes.

::: pitfall pit:qdr-high-order-newton-cotes
A table of Newton-Cotes weights for $n = 10$ looks like progress over Simpson's rule, since its degree is 11. In practice the rule amplifies rounding and data errors, and for functions such as Runge's it does not converge. Use composite rules of low degree, or Gauss or Clenshaw-Curtis rules, whose weights are all positive.
:::

::: check chk:qdr-interpolatory
1. Use the moment equations to find the weights $\alpha_0, \alpha_1, \alpha_2, \alpha_3$ of the closed rule with $n = 3$.
2. Show that $\sum_j w_j = b - a$ for every rule of degree at least 0.
3. The values of $f$ carry errors of at most $10^{-10}$. Bound the resulting error of the closed rule with $n = 12$ on $[0, 1]$, and of Simpson's rule.
:::
