---
title: The classical families
---

## Definitions

Three weights occur again and again: a product of powers on a bounded interval, a power times $e^{-x}$ on a half-line, and $e^{-x^2}$ on the line. Their polynomials have explicit formulas. By tradition they are not normalized to the norm 1. A value or a coefficient fixes the constant factor.

In this section $\alpha, \beta > -1$ are real, so that the weights are integrable. The [[pochhammer-symbol|Pochhammer symbol]] $(a)_n = a(a+1) \cdots (a+n-1)$ is the one of @eq:gmfn-pochhammer.

::: definition def:opol-classical (The classical families) {lean="none: Mathlib has the Hermite polynomials for another weight, the shifted Legendre polynomials and the Chebyshev polynomials, but not these families"}
For $n \ge 0$ the polynomials of the table have the degree $n$. Each of them is orthogonal, for its weight, to all polynomials of a degree less than $n$. The last column fixes the constant factor.

| Name | Symbol | Weight | Normalization |
|---|---|---|---|
| Jacobi | $P_n^{(\alpha,\beta)}$ | $(1 - x)^\alpha (1 + x)^\beta$ on $(-1, 1)$ | $P_n^{(\alpha,\beta)}(1) = \frac{(\alpha + 1)_n}{n!}$ |
| Gegenbauer | $C_n^{(\lambda)}$, $\lambda > -\frac12$, $\lambda \ne 0$ | $(1 - x^2)^{\lambda - 1/2}$ on $(-1, 1)$ | $C_n^{(\lambda)}(1) = \frac{(2\lambda)_n}{n!}$ |
| Laguerre | $L_n^{(\alpha)}$ | $x^\alpha e^{-x}$ on $(0, \infty)$ | $L_n^{(\alpha)}(0) = \frac{(\alpha + 1)_n}{n!}$ |
| Hermite | $H_n$ | $e^{-x^2}$ on $\mathbb{R}$ | the coefficient of $x^n$ is $2^n$ |

The first line is a **Jacobi polynomial**, the second a **Gegenbauer polynomial** and the third a **Laguerre polynomial**.
:::

The definition makes sense. By @thm:opol-recurrence the polynomial is a multiple of $p_n$. By @thm:opol-zeros $p_n$ has no zero at an end of the interval, so exactly one multiple has the given value. The given values are not 0. The Hermite polynomials are the same as in N8, because the formula @eq:plch-rodrigues of N8 has the same first coefficient.

@fig:opol-families shows one polynomial of each family with its weight. The zeros lie where the weight lives.

::: figure fig:opol-families {fig=n23-opol-families width=1}
(a) $P_5$ with the weight 1 on $[-1, 1]$. (b) $L_5 = L_5^{(0)}$ with the weight $e^{-x}$. The parts of the curve above 4 and below $-4$ are cut off. (c) $H_5$ divided by 100, with the weight $e^{-x^2}$. The weights are dashed. The dots are the zeros.
:::

The families contain many old friends.

- For $\alpha = \beta = 0$ the weight is 1 and the value at 1 is 1. So $P_n^{(0,0)} = P_n$ is the [[legendre-polynomial-ode|Legendre polynomial]] of N4, by @thm:frob-legendre-orthogonal.
- The Gegenbauer polynomials are Jacobi polynomials with $\alpha = \beta = \lambda - \frac12$ and a different factor:
$$ C_n^{(\lambda)} = \frac{(2\lambda)_n}{(\lambda + \frac12)_n} \, P_n^{(\lambda - 1/2, \, \lambda - 1/2)} . $$ {#eq:opol-gegenbauer-jacobi}
- $C_n^{(1/2)} = P_n$, and $C_n^{(1)} = U_n$ is the Chebyshev polynomial of the second kind with the weight $\sqrt{1 - x^2}$ and the value $n + 1$ at 1.
- For $\alpha = \beta = -\frac12$ the weight is $(1 - x^2)^{-1/2}$, so $P_n^{(-1/2,-1/2)} = \frac{(1/2)_n}{n!} \, T_n$ by @ex:opol-chebyshev.

::: pitfall pit:opol-normalization (Same name, other factor)
Before you use a formula from a table, look at the normalization. Many books and Mathlib take the weight $e^{-x^2/2}$ for the Hermite polynomials and the first coefficient 1. These polynomials are $2^{-n/2} H_n(x/\sqrt2)$. Some books multiply $L_n^{(\alpha)}$ by $n!$. For $\lambda = 0$ our normalization would give $C_n^{(0)} = 0$ for $n \ge 1$, so we exclude this case. The limit $\lim_{\lambda \to 0} \frac1\lambda C_n^{(\lambda)} = \frac2n T_n$ takes its place.
:::

## The formulas of Rodrigues

::: theorem thm:opol-rodrigues (The formulas of Rodrigues) {lean="none: Mathlib has the Hermite case as Polynomial.hermite_eq_deriv_gaussian for another weight; the tie comes with the Lean file of the volume"}
For $n \ge 0$, and $x$ in the open interval of the weight,
$$ P_n^{(\alpha,\beta)}(x) = \frac{(-1)^n}{2^n \, n!} \, (1 - x)^{-\alpha} (1 + x)^{-\beta} \, \frac{d^n}{dx^n} \Big( (1 - x)^{\alpha + n} (1 + x)^{\beta + n} \Big) , $$ {#eq:opol-rodrigues-jacobi}
$$ L_n^{(\alpha)}(x) = \frac{x^{-\alpha} e^x}{n!} \, \frac{d^n}{dx^n} \Big( x^{n + \alpha} e^{-x} \Big) , \qquad H_n(x) = (-1)^n \, e^{x^2} \, \frac{d^n}{dx^n} e^{-x^2} . $$ {#eq:opol-rodrigues}
:::

::: proof
Let $w$ be the weight, and let $\varphi(x) = 1 - x^2$, $x$ and $1$ in the three cases. Then
$$ \frac{w'}{w} = \frac{\psi}{\varphi} \qquad \text{with} \quad \psi(x) = \beta - \alpha - (\alpha + \beta) x , \quad \alpha - x , \quad -2x . $$ {#eq:opol-pearson}
We study the function $R_n = \frac1w \, (w \varphi^n)^{(n)}$.

*It is a polynomial.* Let $r$ be a polynomial of degree at most $k$ and let $m \ge 1$. Then
$$ (w \varphi^m r)' = w \varphi^{m-1} \big( \psi \, r + m \, \varphi' \, r + \varphi \, r' \big) , $$ {#eq:opol-rodrigues-step}
and the bracket is a polynomial of degree at most $k + 1$. We start with $w \varphi^n$ and use this $j$ times. So $(w \varphi^n)^{(j)} = w \varphi^{n-j} r_j$ with a polynomial $r_j$ of degree at most $j$, for $j \le n$. In particular $R_n = r_n$ has a degree of at most $n$.

*It is orthogonal.* Let $q$ be a polynomial of a degree less than $n$. We integrate $\int q \, R_n \, w \, dx = \int q \, (w \varphi^n)^{(n)} \, dx$ by parts $n$ times. The boundary terms contain $(w \varphi^n)^{(j)} = w \varphi^{n-j} r_j$ with $j \le n - 1$. The function $w \varphi$ times a polynomial tends to 0 at both ends of the interval, since $\alpha + 1 > 0$ and $\beta + 1 > 0$, or because of the exponential function. So the boundary terms are 0, and the integral is $(-1)^n \int q^{(n)} w \varphi^n \, dx = 0$. So $R_n$ is a multiple of $p_n$.

*The factor.* For the Jacobi weight the product rule gives
$$ R_n(x) = (1 - x)^{-\alpha} (1 + x)^{-\beta} \sum_{k=0}^n \binom nk \, \Big( (1 - x)^{\alpha + n} \Big)^{(k)} \Big( (1 + x)^{\beta + n} \Big)^{(n-k)} . $$
The term with the index $k$ contains the factor $(1 - x)^{n-k}$. So at $x = 1$ only $k = n$ remains, and $R_n(1) = (-1)^n (\alpha + 1)_n \, 2^n$. With the factor $\frac{(-1)^n}{2^n n!}$ this is the value of the definition. For the Laguerre weight in the same way only the term with all derivatives on $x^{n+\alpha}$ remains at $x = 0$, and $R_n(0) = (\alpha + 1)_n$. For the Hermite weight @eq:opol-rodrigues-step gives $r_{j+1} = -2x \, r_j + r_j'$ with $r_0 = 1$. So $r_n$ has the first coefficient $(-2)^n$.
:::

In @eq:opol-rodrigues-jacobi we replace $x$ by $-x$ and get the symmetry
$$ P_n^{(\alpha,\beta)}(-x) = (-1)^n \, P_n^{(\beta,\alpha)}(x) , \qquad \text{so} \quad P_n^{(\alpha,\beta)}(-1) = (-1)^n \, \frac{(\beta + 1)_n}{n!} . $$ {#eq:opol-jacobi-symmetry}
For the Laguerre polynomials the product rule gives all coefficients at once:
$$ L_n^{(\alpha)}(x) = \sum_{k=0}^n \frac{(-x)^k}{k!} \cdot \frac{(\alpha + k + 1)_{n-k}}{(n - k)!} . $$ {#eq:opol-laguerre-sum}
For example, $L_1^{(\alpha)}(x) = \alpha + 1 - x$ and $L_2^{(0)}(x) = 1 - 2x + \frac{x^2}2$.

## Differential equations

::: proposition prop:opol-classical-ode (The equations of order two) {lean="none: Mathlib has no differential equations for these families"}
1. The polynomials $y = P_n^{(\alpha,\beta)}$, $y = L_n^{(\alpha)}$ and $y = H_n$ satisfy, in this order,
$$ (1 - x^2) \, y'' + \big( \beta - \alpha - (\alpha + \beta + 2) x \big) \, y' + n (n + \alpha + \beta + 1) \, y = 0 , $$ {#eq:opol-ode-jacobi}
$$ x \, y'' + (\alpha + 1 - x) \, y' + n \, y = 0 , \qquad y'' - 2x \, y' + 2n \, y = 0 . $$ {#eq:opol-ode}
2. With the [[hypergeometric-function|hypergeometric function]] $F$ of @def:hygf-gauss
$$ P_n^{(\alpha,\beta)}(x) = \frac{(\alpha + 1)_n}{n!} \, F \Big( -n, \; n + \alpha + \beta + 1; \; \alpha + 1; \; \frac{1 - x}{2} \Big) . $$ {#eq:opol-hypergeometric}
:::

::: proof
*Part 1.* Let $Dy = \frac1w (w \varphi \, y')'$. By @eq:opol-rodrigues-step with $m = 1$ we have $Dy = \varphi \, y'' + (\psi + \varphi') \, y'$. In the three cases $\psi + \varphi'$ is $\beta - \alpha - (\alpha + \beta + 2) x$, $\alpha + 1 - x$ and $-2x$. So $D$ sends a polynomial to a polynomial of the same or a lower degree. For polynomials $y$ and $q$ we integrate by parts, and the boundary terms are 0 as before:
$$ \int (Dy) \, q \, w \, dx = -\int w \varphi \, y' q' \, dx = \int y \, (Dq) \, w \, dx . $$
Let $y$ be the polynomial of degree $n$ of the family, and let $q$ have a degree less than $n$. Then $Dq$ has a degree less than $n$, so the right side is 0. So $Dy$ is orthogonal to all polynomials of a degree less than $n$, and its degree is at most $n$. So $Dy = \nu \, y$ with a number $\nu$. The coefficients of $x^n$ give $\nu = -n(n - 1) - n(\alpha + \beta + 2)$, $-n$ and $-2n$.

*Part 2.* Let $x = 1 - 2t$ and $u(t) = y(x)$ with $y = P_n^{(\alpha,\beta)}$. Then $u' = -2y'$, $u'' = 4y''$ and $1 - x^2 = 4t(1 - t)$. The equation @eq:opol-ode-jacobi becomes
$$ t (1 - t) \, u'' + \big( \alpha + 1 - (\alpha + \beta + 2) t \big) \, u' + n (n + \alpha + \beta + 1) \, u = 0 . $$
This is the hypergeometric equation with $a = -n$, $b = n + \alpha + \beta + 1$ and $c = \alpha + 1 > 0$. By @prop:hygf-ode a solution that is holomorphic near 0 is a multiple of $F(a, b; c; t)$. The value at $t = 0$ is $y(1) = \frac{(\alpha + 1)_n}{n!}$.
:::

The two formulas for the value at $-1$ check each other. In @eq:opol-hypergeometric the sum of Vandermonde (@cor:hygf-vandermonde) gives $F(-n, n + \alpha + \beta + 1; \alpha + 1; 1) = \frac{(-n - \beta)_n}{(\alpha + 1)_n} = (-1)^n \frac{(\beta + 1)_n}{(\alpha + 1)_n}$, and this agrees with @eq:opol-jacobi-symmetry.

## Norms and recurrences

::: proposition prop:opol-norms (Norms) {lean="none: Mathlib has the Chebyshev case as Polynomial.Chebyshev.integral_eval_T_real_mul_eval_T_real_measureT_of_ne; the tie comes with the Lean file of the volume"}
For $n \ge 1$
$$ \int_{-1}^1 P_n^{(\alpha,\beta)}(x)^2 \, (1 - x)^\alpha (1 + x)^\beta \, dx = \frac{2^{\alpha+\beta+1}}{2n + \alpha + \beta + 1} \cdot \frac{\Gamma(n + \alpha + 1) \, \Gamma(n + \beta + 1)}{n! \; \Gamma(n + \alpha + \beta + 1)} . $$ {#eq:opol-norm-jacobi}
For $n = 0$ the integral is $2^{\alpha+\beta+1} \frac{\Gamma(\alpha + 1) \, \Gamma(\beta + 1)}{\Gamma(\alpha + \beta + 2)}$. For $n \ge 0$
$$ \int_0^\infty L_n^{(\alpha)}(x)^2 \, x^\alpha e^{-x} \, dx = \frac{\Gamma(n + \alpha + 1)}{n!} , \qquad \int_{-\infty}^\infty H_n(x)^2 \, e^{-x^2} \, dx = 2^n \, n! \, \sqrt\pi . $$ {#eq:opol-norm}
:::

::: proof
Let $y = \frac{c}{w} (w \varphi^n)^{(n)}$ be the formula of Rodrigues, and let $k_n$ be the coefficient of $x^n$ in $y$. We integrate by parts $n$ times as in the proof of @thm:opol-rodrigues:
$$ \int y^2 \, w \, dx = c \int y \, (w \varphi^n)^{(n)} \, dx = (-1)^n \, c \; n! \, k_n \int w \, \varphi^n \, dx . $$ {#eq:opol-norm-general}

*Jacobi.* Here $c = \frac{(-1)^n}{2^n n!}$. From @eq:opol-hypergeometric, with $(-n)_n = (-1)^n n!$,
$$ k_n = \frac{(\alpha + 1)_n}{n!} \cdot \frac{(-n)_n \, (n + \alpha + \beta + 1)_n}{(\alpha + 1)_n \, n!} \Big( -\frac12 \Big)^n = \frac{(n + \alpha + \beta + 1)_n}{2^n \, n!} . $$ {#eq:opol-jacobi-leading}
With $x = 1 - 2t$ the last integral is a beta integral (@prop:gz-beta-gamma):
$$ \int_{-1}^1 (1 - x)^{\alpha+n} (1 + x)^{\beta+n} \, dx = 2^{2n+\alpha+\beta+1} \, \frac{\Gamma(n + \alpha + 1) \, \Gamma(n + \beta + 1)}{\Gamma(2n + \alpha + \beta + 2)} . $$
For $n = 0$ this is the claim. For $n \ge 1$ the number $n + \alpha + \beta + 1$ is positive, so $(n + \alpha + \beta + 1)_n = \frac{\Gamma(2n + \alpha + \beta + 1)}{\Gamma(n + \alpha + \beta + 1)}$. With $\Gamma(2n + \alpha + \beta + 2) = (2n + \alpha + \beta + 1) \, \Gamma(2n + \alpha + \beta + 1)$ the product is @eq:opol-norm-jacobi.

*Laguerre.* Here $c = \frac{1}{n!}$, $k_n = \frac{(-1)^n}{n!}$ by @eq:opol-laguerre-sum, and $\int_0^\infty x^{n+\alpha} e^{-x} \, dx = \Gamma(n + \alpha + 1)$.

*Hermite.* Here $c = (-1)^n$, $k_n = 2^n$, and $\int e^{-x^2} \, dx = \sqrt\pi$.
:::

The norms and the first coefficients give the numbers of the recurrence.

| Weight | $a_n$ for $n \ge 1$ | $b_n$ for $n \ge 0$ |
|---|---|---|
| $1$ on $(-1, 1)$ | $\frac{n}{\sqrt{4n^2 - 1}}$ | $0$ |
| $(1 - x^2)^{\lambda - 1/2}$ | $\frac12 \sqrt{\frac{n (n + 2\lambda - 1)}{(n + \lambda)(n + \lambda - 1)}}$ | $0$ |
| $x^\alpha e^{-x}$ on $(0, \infty)$ | $\sqrt{n (n + \alpha)}$ | $2n + \alpha + 1$ |
| $e^{-x^2}$ on $\mathbb{R}$ | $\sqrt{n/2}$ | $0$ |

For the general Jacobi weight, with $s = \alpha + \beta$,
$$ a_n^2 = \frac{4n (n + \alpha)(n + \beta)(n + s)}{(2n + s)^2 (2n + s + 1)(2n + s - 1)} , \qquad b_n = \frac{\beta^2 - \alpha^2}{(2n + s)(2n + s + 2)} . $$ {#eq:opol-jacobi-ab}
If a factor appears above and below, we cancel it before we put in numbers. This matters for $a_1$ with $s = -1$ and for $b_0$ with $s = 0$. In the table it matters for $a_1$ with $\lambda = 0$.

To see this, let $h_n = \int y^2 \, w \, dx$. Then $\kappa_n = |k_n| / \sqrt{h_n}$, and $a_n = \kappa_{n-1}/\kappa_n$. For the Laguerre weight $\kappa_n^2 = \frac{1}{n! \, \Gamma(n + \alpha + 1)}$, so $a_n^2 = n(n + \alpha)$. The other quotients are computed in the same way, and the row for $(1 - x^2)^{\lambda - 1/2}$ is the case $\alpha = \beta = \lambda - \frac12$. For $b_n$ let $x^n + d_n x^{n-1} + \cdots$ be the polynomial $\pi_n = p_n/\kappa_n$. The coefficients of $x^n$ in @eq:opol-monic give $b_n = d_n - d_{n+1}$. By @eq:opol-laguerre-sum $d_n = -n(n + \alpha)$ for the Laguerre weight. By @eq:opol-hypergeometric
$$ d_n = \frac{n (\alpha - \beta)}{2n + \alpha + \beta} $$ {#eq:opol-jacobi-second}
for the Jacobi weight, and $b_n = d_n - d_{n+1}$ is the formula above.

::: check chk:opol-classical
1. Which measure and which numbers $a_n$ belong to $U_n = C_n^{(1)}$?
2. Compute $P_1^{(\alpha,\beta)}$ from @eq:opol-hypergeometric, and find its zero. Compare it with $b_0$.
3. Why does the proof of @thm:opol-rodrigues fail for $\alpha = -1$?
:::
