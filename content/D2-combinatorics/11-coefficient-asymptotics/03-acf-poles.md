---
title: Rational and meromorphic functions
---

The growth rate is the first part of @eq:acf-shape. For a rational function the partial fractions of D1 give the whole formula, and the same idea works for a function whose nearest singularities are points where a denominator is zero.

::: definition def:acf-dominant-singularity (Dominant singularity)
Let $A(z) = \sum a_n z^n$ have the radius of convergence $R$ with $0 < R < \infty$. A **dominant singularity** of $A$ is a point $\zeta$ with $\lvert \zeta \rvert = R$ such that $A$ cannot be extended to an analytic function on any disc around $\zeta$.
:::

::: lean def:acf-dominant-singularity
:::

For a rational function $P/Q$ in lowest terms, the singularities are the roots of $Q$, which are [poles]{.idx} of $A$, and the dominant ones are the roots of the smallest absolute value. For a series with nonnegative coefficients, $R$ itself is a dominant singularity by @thm:acf-pringsheim.

## Rational functions

::: theorem thm:acf-rational-asymptotics (Rational functions) {lean="none: needs partial fractions over `ℂ`"}
Let $A(x) = P(x)/Q(x)$ with $P$ and $Q$ without common root and $Q(0) \ne 0$. Let $\rho$ be a root of $Q$ of the smallest absolute value, with multiplicity $m$, and suppose that each other root of $Q$ with absolute value $\lvert \rho \rvert$ has multiplicity less than $m$. Write $Q(x) = (1 - x/\rho)^m Q_1(x)$. Then
$$ a_n = \frac{P(\rho)}{Q_1(\rho) \, (m - 1)!} \, n^{m-1} \rho^{-n} \bigl( 1 + O(1/n) \bigr) . $$ {#eq:acf-rational}
For a simple root, $m = 1$, the constant is $P(\rho)/Q_1(\rho) = -P(\rho)/\bigl(\rho \, Q'(\rho)\bigr)$.
:::

::: proof
By partial fractions (@rem:gf-partial-fractions),
$$ A(x) = E(x) + \sum_{\zeta} \sum_{k=1}^{m_\zeta} \frac{c_{\zeta, k}}{(1 - x/\zeta)^k} , $$
where $E$ is a polynomial and $\zeta$ runs over the roots of $Q$ with their multiplicities $m_\zeta$. By @eq:gf-negative-powers the coefficient of $x^n$ in $(1 - x/\zeta)^{-k}$ is $\binom{n + k - 1}{k - 1} \zeta^{-n}$, a polynomial in $n$ of degree $k - 1$ with the leading coefficient $1/(k - 1)!$, times $\zeta^{-n}$. So the term with $\zeta = \rho$ and $k = m$ is $c_{\rho, m} \, n^{m-1} \rho^{-n} / (m - 1)! \cdot (1 + O(1/n))$. Each other term is $O(n^{m-2} \lvert \rho \rvert^{-n})$ or smaller: it has a smaller degree in $n$, or a root $\zeta$ with $\lvert \zeta \rvert > \lvert \rho \rvert$, and then $\lvert \zeta \rvert^{-n} n^{k} = O(\lvert \rho \rvert^{-n} / n)$. To find $c_{\rho, m}$, multiply the partial fractions by $(1 - x/\rho)^m$ and let $x \to \rho$. All terms tend to 0 except $c_{\rho, m}$, and on the left $(1 - x/\rho)^m A(x) = P(x)/Q_1(x) \to P(\rho)/Q_1(\rho)$. For $m = 1$, the derivative of $Q = (1 - x/\rho) Q_1$ at $\rho$ is $Q'(\rho) = -Q_1(\rho)/\rho$.
:::

@fig:acf-poles shows the roots of three denominators. In the first, $x/(1 - x - x^2)$, the roots are $1/\varphi \approx 0.618$ and $-\varphi$. With $\rho = 1/\varphi$, $P(\rho) = \rho$ and $Q'(\rho) = -1 - 2\rho = -\sqrt5$, so the constant is $1/\sqrt5$ and $F_n = \varphi^n/\sqrt5 + O(\varphi^{-n})$. The error is so small that $F_n$ is the nearest integer to $\varphi^n / \sqrt5$ for all $n \ge 0$.

::: figure fig:acf-poles {fig=d2-acf-poles width=1.0}
The roots of three denominators in the complex plane, with the unit circle dashed. The coloured circle marks the root that gives the growth. Left: $1 - x - x^2$, with one dominant root at $1/\varphi$. Middle: $(1 - x)(1 - x^2)(1 - x^3)$, with all its roots on the unit circle, and the triple root at 1 wins by its multiplicity. Right: $1 - 4x^2 + x^4$, with two dominant roots $\pm 0.518$, and the coefficients are 0 for odd $n$.
:::

In the middle panel the partitions of $n$ into parts 1, 2 and 3 have the generating function $1/\bigl((1 - x)(1 - x^2)(1 - x^3)\bigr)$. All its poles lie on the unit circle: $1$ with multiplicity 3, $-1$ with multiplicity 2, and the two cube roots $e^{\pm 2\pi i/3}$ of 1. The root 1 has the largest multiplicity, so it wins. Here $Q_1(x) = (1 + x)(1 + x + x^2)$ has $Q_1(1) = 6$, and @eq:acf-rational gives $n^2/12$. The exact count is the nearest integer to $(n + 3)^2/12$, and the factor $1 + O(1/n)$ in @eq:acf-rational is needed.

In the right panel the denominator is a polynomial in $x^2$. It is the denominator of the domino tilings of a $3 \times n$ strip in @eq:tfm-domino-3n. Its two dominant roots $\pm\rho$ have the same multiplicity, and the theorem does not apply. The two terms $c \rho^{-n}$ and $c' (-\rho)^{-n}$ cancel for odd $n$ and add for even $n$. In general several dominant singularities give periodic factors, and the right tool is to write $A(x) = B(x^2)$, or to add the contributions of all of them.

## Meromorphic functions

A function is [meromorphic]{.idx} on a disc when it is analytic there except at isolated points where it has the form $f(z)/(z - \zeta)^m$ with $f$ analytic and $f(\zeta) \ne 0$. Such a point is a pole of order $m$. Quotients of analytic functions are meromorphic, with poles at the zeros of the denominator. The next theorem handles one simple pole, and the proof uses the two facts stated in the Link section on the radius.

::: theorem thm:acf-meromorphic (One simple pole) {lean="none: needs Cauchy estimates for the remainder; long"}
Let $A(z)$ be analytic on the disc $\lvert z \rvert < R'$ except at one point $\rho$ with $0 < \lvert \rho \rvert < R'$, and suppose that $(1 - z/\rho) A(z)$ tends to a number $c \ne 0$ as $z \to \rho$. Then for each $r$ with $\lvert \rho \rvert < r < R'$,
$$ a_n = c \, \rho^{-n} + O(r^{-n}) . $$ {#eq:acf-meromorphic}
:::

::: proof
The function $B(z) = A(z) - c/(1 - z/\rho)$ is analytic on the disc $\lvert z \rvert < R'$ except perhaps at $\rho$. Near $\rho$ it equals $\bigl((1 - z/\rho) A(z) - c\bigr) / (1 - z/\rho)$, and the numerator is analytic and 0 at $\rho$. By fact 2 the numerator is a power series in $z - \rho$ near $\rho$, without a constant term. So the quotient is a power series in $z - \rho$ as well, and $B$ extends to an analytic function at $\rho$. By fact 2 of the Link section on the radius, the series of $B$ has radius at least $R'$. So its coefficients have the growth rate at most $1/R'$ by @thm:acf-growth-radius, and they are $O(r^{-n})$ for each $r < R'$. The coefficients of $c/(1 - z/\rho)$ are $c \rho^{-n}$.
:::

The error term is exponentially smaller than the main term. The next pole sets $R'$, and with it the size of the error. The theorem extends to several poles on the way: each pole of order $m$ adds a term like @eq:acf-rational, and the error comes from the next singularity.

::: proposition prop:acf-surjections (Ordered set partitions) {lean="none: rests on thm:acf-meromorphic"}
The numbers $a_n$ of ordered set partitions of $[n]$ satisfy
$$ \frac{a_n}{n!} = \frac{1}{2 (\log 2)^{n+1}} + O(r^{-n}) $$
for each $r < \lvert \log 2 + 2\pi i \rvert \approx 6.3213$. So $a_n \sim n! / \bigl( 2 (\log 2)^{n+1} \bigr)$.
:::

::: proof
By @eq:lbl-fubini, $\sum a_n z^n / n! = 1/(2 - e^z)$. The function $e^z$ is analytic everywhere, so $A$ is analytic except where $e^z = 2$, that is at $z_k = \log 2 + 2 \pi i k$ for integers $k$. The nearest is $z_0 = \log 2 \approx 0.6931$, and the next ones are $z_{\pm 1}$, at distance $R' = \sqrt{(\log 2)^2 + 4\pi^2} \approx 6.3213$. Near $\log 2$, $2 - e^z = 2 - 2 e^{z - \log 2} = -2(z - \log 2) + O\bigl((z - \log 2)^2\bigr)$, so
$$ (1 - z/\log 2) A(z) = \frac{-(z - \log 2)/\log 2}{2 - e^z} \to \frac{1}{2 \log 2} . $$
@thm:acf-meromorphic with $c = 1/(2 \log 2)$ gives the formula.
:::

@fig:acf-surjections shows how good the formula is. Its relative error falls by a factor of about $\log 2 / 6.32 \approx 0.11$ at each step, as the next poles predict. At $n = 10$ the formula is off by $5 \cdot 10^{-11}$ of the value, and rounding it gives the exact $a_n$ for all $n \le 16$.

::: figure fig:acf-surjections {fig=d2-acf-surjections width=0.9}
The relative error of $n!/\bigl(2 (\log 2)^{n+1}\bigr)$ as an approximation of the number of ordered set partitions of $[n]$, on a logarithmic scale, for $n$ from 1 to 20. The points fall on a line of slope about $\log_{10} 0.1097 \approx -0.96$, coloured, which the pair of poles $\log 2 \pm 2 \pi i$ predicts. The sign of the error follows the pattern $+, +, -, -$ with a period of about $4.3$, as the contributions of these two complex poles turn around.
:::

::: proposition prop:acf-derangements (Derangements) {lean="none: this library has only the limit, not the error term and the nearest integer"}
The numbers $D_n$ of [[derangement|derangements]] of $[n]$ satisfy $D_n / n! = e^{-1} + O(r^{-n})$ for each $r > 1$, and $D_n$ is the nearest integer to $n!/e$ for $n \ge 1$.
:::

::: proof
By @cor:lbl-derangements-egf, $\sum D_n z^n/n! = e^{-z}/(1 - z)$. This function is analytic except at $z = 1$, where $(1 - z) A(z) \to e^{-1}$. @thm:acf-meromorphic applies with each $R' > 1$. For the second claim, $D_n/n! = \sum_{k=0}^{n} (-1)^k / k!$, so $\lvert D_n - n!/e \rvert = n! \, \bigl\lvert \sum_{k > n} (-1)^k / k! \bigr\rvert < n!/(n + 1)! = 1/(n + 1)$, since the signs alternate and the terms decrease. For $n \ge 1$ this is at most $\tfrac12$.
:::

These examples show the second principle of the chapter. The location of the dominant singularity gives $K$ in @eq:acf-shape, and its nature gives the factor $n^\beta$: a simple pole gives $n^0$, a pole of order $m$ gives $n^{m-1}$. @sec:acf-singularity shows that a square root gives $n^{-3/2}$. When there is no singularity at all, as for $e^z$, the next two sections replace it with a saddle point.

::: check chk:acf-poles
1. Find the asymptotic form of the coefficients of $1/\bigl((1 - x)^2 (1 - 2x)\bigr)$ and of $1/(1 - 2x)^2$.
2. The surjections of $[n]$ onto $[2]$ number $2^n - 2$. Which part of @thm:acf-rational-asymptotics gives $2^n$, and which gives the $-2$?
3. Find the dominant singularities of $1/(1 - x^3)$ and of $1/\bigl((1 - x^3)(1 - 2x)\bigr)$.
:::
