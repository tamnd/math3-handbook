---
title: Partial fractions
---

N1 integrated rational functions with partial fractions (@thm:partial-fractions). The proof of @thm:laur-rational gives the complex form of that theorem, and it also tells how to find the coefficients.

## The decomposition

::: corollary cor:laur-partial-fractions (Partial fractions) {lean="none: Mathlib has only the algebraic form for coprime factors; the step to the principal parts at the zeros is long"}
Let $P$ and $Q$ be polynomials without common zeros, with $Q$ not constant. Let $a_1, \dots, a_k$ be the distinct zeros of $Q$, with orders $m_1, \dots, m_k$. Then there are a polynomial $S$ and numbers $A_{jn}$ with
$$ \frac{P(z)}{Q(z)} = S(z) + \sum_{j = 1}^{k} \sum_{n = 1}^{m_j} \frac{A_{jn}}{(z - a_j)^n} . $$ {#eq:laur-partial-fractions}
Here $S$ is the quotient in the division of $P$ by $Q$, and $\sum_n A_{jn} (z - a_j)^{-n}$ is the principal part of $P/Q$ at $a_j$. The decomposition is unique.
:::

::: proof
Let $f = P/Q$. Since $P(a_j) \ne 0$, @eq:laur-quotient shows that $f$ has a pole of order $m_j$ at $a_j$. So $f$ is meromorphic on $\hat{\mathbb{C}}$, and @thm:laur-rational gives $f = c + P_\infty + \sum_j P_j$, with principal parts $P_j$ of the stated form. Divide with remainder, $P = SQ + T$ with $\deg T < \deg Q$. Then
$$ c + P_\infty(z) - S(z) = \frac{T(z)}{Q(z)} - \sum_j P_j(z) . $$
The left side is a polynomial, and the right side tends to $0$ as $z \to \infty$. So both sides are $0$, and $c + P_\infty = S$. Uniqueness holds since the principal parts and $S$ are determined by $f$, by @prop:laur-uniqueness.
:::

## Finding the coefficients

Let $a$ be a pole of order $m$ of $f$, and put $g(z) = (z - a)^m f(z)$, holomorphic near $a$ by @thm:laur-pole-order. The Taylor coefficients of $g$ are the Laurent coefficients of $f$ shifted by $m$. So
$$ A_n = c_{-n} = \frac{g^{(m - n)}(a)}{(m - n)!} \qquad (1 \le n \le m) . $$ {#eq:laur-pf-coefficients}
For a simple pole this is $A_1 = g(a) = P(a)/Q'(a)$, by @eq:laur-simple-pole.

::: example ex:laur-partial-fractions (A double pole)
Let $f(z) = \frac{1}{(z - 1)^2 (z + 1)}$. At $-1$ the pole is simple, and $A = 1/(-2)^2 = \frac14$. At $1$ the pole is double, and $g(z) = 1/(z + 1)$ gives $g(1) = \frac12$ and $g'(1) = -\frac14$. So
$$ \frac{1}{(z - 1)^2 (z + 1)} = \frac{1/4}{z + 1} - \frac{1/4}{z - 1} + \frac{1/2}{(z - 1)^2} . $$
At $z = 0$ both sides are $1$.
:::

@fig:laur-partial-fractions shows the function of @ex:laur-partial-fractions and its two principal parts on the real line. Near each pole the function and its principal part there have the same graph, up to a bounded difference.

::: figure fig:laur-partial-fractions {fig=n5-laur-partial-fractions width=0.6}
The function $f(x) = 1/((x - 1)^2 (x + 1))$ (solid) on $-3 \le x \le 3$, its principal part $\frac{1}{4(x + 1)}$ at $-1$ (dashed) and its principal part $-\frac{1}{4(x - 1)} + \frac{1}{2(x - 1)^2}$ at $1$ (dotted). The function is the sum of the two principal parts, and the polynomial part $S$ is $0$.
:::

::: example ex:laur-roots-of-unity (Poles at the roots of unity)
Let $n \ge 1$ and $\omega = e^{2\pi i/n}$. The function $1/(z^n - 1)$ has simple poles at the points $\omega^k$, $0 \le k < n$. By @eq:laur-simple-pole the coefficient at $\omega^k$ is $1/(n \omega^{k(n - 1)}) = \omega^k/n$, since $\omega^{kn} = 1$. So
$$ \frac{1}{z^n - 1} = \frac{1}{n} \sum_{k = 0}^{n - 1} \frac{\omega^k}{z - \omega^k} . $$
:::

## Real coefficients

Let $P$ and $Q$ have real coefficients. Then $\overline{f(\bar z)} = f(z)$, so the poles that are not real come in pairs $a$ and $\bar a$, and the principal part at $\bar a$ is the conjugate of the principal part at $a$. For a simple pole $a$ with coefficient $A$, the pair of terms gives
$$ \frac{A}{z - a} + \frac{\bar A}{z - \bar a} = \frac{2 \operatorname{Re}(A) \, z - 2 \operatorname{Re}(A \bar a)}{z^2 - 2 \operatorname{Re}(a) \, z + |a|^2} . $$
For real $x$ this is a term $(Bx + C)/(x^2 + px + q)$ of @eq:tech-partial-fractions, with an irreducible quadratic. For example, $1/(x^2 + 1) = \frac{-i/2}{x - i} + \frac{i/2}{x + i}$, and the pair adds up to $1/(x^2 + 1)$ again. The complex form needs no quadratic factors, and its coefficients come from @eq:laur-pf-coefficients without a linear system.

::: check chk:laur-partial-fractions
1. Write $\frac{z^3}{z^2 - 1}$ as a polynomial plus principal parts.
2. Find the partial fractions of $\frac{1}{z^2 (z - 2)}$.
3. Show that $\sum_{k=0}^{n-1} \omega^k = 0$ for $n \ge 2$ from @ex:laur-roots-of-unity, by comparing the behaviour of both sides as $z \to \infty$.
:::
