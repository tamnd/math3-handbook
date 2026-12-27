---
title: Definable sets and functions
---

Tarski's theorem tells us what the definable sets of a real closed field look like. On the line they are simple, and this has strong consequences: the definable functions grow at most like powers, so the exponential function is not definable. Each statement of this section holds in every real closed field $R$, except where we name $\mathbb{R}$.

## The line

::: corollary cor:rcfm-line (Definable subsets of the line)
Let $R$ be a real closed field. Each subset of $R$ that is definable with parameters is a finite union of points and open intervals. The ends of the intervals lie in $R$ or are $\pm \infty$.
:::

::: proof
By @cor:rcfm-tarski-seidenberg the set is built from sets $\{x : f(x) = 0\}$ and $\{x : f(x) > 0\}$ with $f \in R[x]$, by finite unions, intersections and complements. Let $c_1 < \dots < c_s$ be the roots of all polynomials $f \neq 0$ that occur. They cut $R$ into the points $c_l$ and the open intervals $(-\infty, c_1)$, $(c_l, c_{l+1})$, $(c_s, \infty)$. By part 3 of @cor:rcfm-intermediate, each $f$ has a constant sign on each of these pieces. So each of the sets is a union of pieces, and unions, intersections and complements of unions of pieces are again unions of pieces.
:::

Chapter 13 studies the ordered structures whose definable subsets of the line are of this kind.

## Closure and interior

On $R^n$ we use the open boxes $(a_1, b_1) \times \dots \times (a_n, b_n)$ as a base of a topology. Then the closure of a set $S$ and its interior $\operatorname{int} S$ are defined by formulas of $\mathcal{L}_{\mathrm{or}}$ in which the set $S$ is a parameter. For instance, $x$ lies in the closure of $S$ if and only if
$$ \forall \varepsilon \, \bigl( \varepsilon > 0 \rightarrow \exists y \, ( y \in S \wedge \lvert x_1 - y_1 \rvert < \varepsilon \wedge \dots \wedge \lvert x_n - y_n \rvert < \varepsilon ) \bigr) . $$
Here $\lvert u \rvert < \varepsilon$ stands for $-\varepsilon < u \wedge u < \varepsilon$. If $S$ is semialgebraic, then $y \in S$ is a formula with parameters, and by @cor:rcfm-tarski-seidenberg the closure is semialgebraic. The interior is the complement of the closure of the complement, so it is semialgebraic as well.

For example, in each real closed field the formula gives $x^2 + y^2 \leq 1$ as the closure of $x^2 + y^2 < 1$. The closure of the shadow in part 2 of @ex:rcfm-shadows is the closed disc.

## Growth

Over $\mathbb{R}$ a polynomial grows at most like a power of $x$. The same holds for each definable function.

::: proposition prop:rcfm-growth (Definable functions grow at most like powers)
Let $R$ be a real closed field, and let $f : (0, \infty) \to R$ be a function whose graph is definable with parameters. Then there are an integer $N \geq 1$ and $c \in R$ such that $\lvert f(x) \rvert \leq x^N$ for all $x > c$.
:::

::: proof
For a polynomial $a \neq 0$ of degree $e$ with leading coefficient $\lambda$ we use this estimate: for all large $x$,
$$ \tfrac{1}{2} \lvert \lambda \rvert \, x^e \leq \lvert a(x) \rvert \leq x^{e+1} . \tag{*} $$
Indeed, if $s$ is the sum of the absolute values of the other coefficients and $x \geq 1$, then $\lvert a(x) - \lambda x^e \rvert \leq s x^{e-1}$. This is at most $\tfrac{1}{2} \lvert \lambda \rvert x^e$ for $x \geq 2s / \lvert \lambda \rvert$, and $\lvert a(x) \rvert \leq (\lvert \lambda \rvert + s) x^e \leq x^{e+1}$ for $x \geq \lvert \lambda \rvert + s$.

By @cor:rcfm-tarski-seidenberg the graph $\Gamma$ of $f$ is a finite union of sets $\{(x, y) : F(x, y) = 0, \, G_1(x, y) > 0, \dots, G_m(x, y) > 0\}$, and we omit the empty ones. In each of them $F$ is not the zero polynomial. Otherwise take a point $(x_0, y_0)$ of it. The polynomials $G_j(x_0, y)$ in $y$ are $> 0$ at $y_0$, so by part 3 of @cor:rcfm-intermediate they are $> 0$ on an interval around $y_0$. Then $\Gamma$ would contain more than one point above $x_0$.

So for each $x > 0$ the value $y = f(x)$ is a root of one of finitely many polynomials $F_i(x, y) = \sum_{k=0}^{d_i} a_{ik}(x) \, y^k$ with $a_{i d_i} \neq 0$. If $d_i = 0$, there is no root for large $x$. For $x$ larger than all roots of the $a_{i d_i}$, the root $y$ satisfies $\lvert y \rvert < 1 + \sum_{k < d_i} \lvert a_{ik}(x) / a_{i d_i}(x) \rvert$, by @lem:rcfm-root-bound. Let $E$ be the largest degree of all $a_{ik}$. By $(*)$, for large $x$ we have $\lvert a_{ik}(x) \rvert \leq x^{E+1}$ and $1 / \lvert a_{i d_i}(x) \rvert \leq 2 / \lvert \lambda \rvert \leq x$, where $\lambda$ is the leading coefficient of $a_{i d_i}$. So each quotient has an absolute value of at most $x^{E+2}$. Let $E'$ be the largest $d_i$. Then $\lvert y \rvert < 1 + E' x^{E+2} \leq x^{E+3}$ for $x \geq 1 + E'$. Take $N = E + 3$ and $c$ larger than all the bounds used.
:::

The proof never differentiates. It uses only the shape of the graph.

::: example ex:rcfm-not-definable (Functions that are not definable)
These statements are about the ordered field $\mathbb{R}$.

1. The function $\exp$ is not definable with parameters. For each $N$ and $x > 0$ we have $\exp(x) \geq x^{N+1} / (N+1)!$, so $\exp(x) > x^N$ for all $x > (N+1)!$. This contradicts @prop:rcfm-growth.
2. The function $\log$ on $(0, \infty)$ is not definable. Otherwise $\exp$ would be, since the graph of $\exp$ is the graph of $\log$ with the coordinates exchanged.
3. The function $\sin$ is not definable. Otherwise the set $\{x : \sin x = 0\} = \pi \mathbb{Z}$ would be definable, and it is an infinite set without intervals, against @cor:rcfm-line.
:::

So each definable function is a root of a polynomial equation, piece by piece, and the functions of analysis need a larger language.

::: check chk:rcfm-definable

1. Write the set $\{x \in R : \exists y \, (y^2 = x^3 - x)\}$ as a union of points and intervals.
2. Find $N$ and $c$ of @prop:rcfm-growth for $f(x) = \sqrt{x^3 + 1}$ on $(0, \infty)$.
3. Is the function $x \mapsto x^x$ on $(0, \infty)$ definable in the ordered field $\mathbb{R}$?
:::
