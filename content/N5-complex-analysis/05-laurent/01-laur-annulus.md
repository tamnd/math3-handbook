---
title: Laurent series
---

A power series converges on a disc. A series in negative powers of $z - a$ is a power series in $w = 1/(z - a)$, so it converges outside a disc. A series with both kinds of powers converges where both parts converge, and this set is a ring.

## Annuli and Laurent series

::: definition def:laur-annulus (Annulus)
Let $a \in \mathbb{C}$ and $0 \le r < R \le \infty$. The **annulus** with centre $a$ and radii $r$ and $R$ is the open set
$$ A(a; r, R) = \{ z \in \mathbb{C} : r < |z - a| < R \} . $$
:::

::: lean def:laur-annulus
:::

For $r = 0$ the annulus is the punctured disc $D'(a, R) = D(a, R) \setminus \{a\}$. For $R = \infty$ it is the outside of the closed disc $\bar D(a, r)$, and $A(a; 0, \infty)$ is the plane without the point $a$.

::: definition def:laur-laurent-series (Laurent series)
A **Laurent series** with centre $a$ is a series
$$ \sum_{n = -\infty}^{\infty} c_n (z - a)^n $$ {#eq:laur-series}
with complex coefficients $c_n$, $n \in \mathbb{Z}$. It converges at $z$ when the two series $\sum_{n \ge 0} c_n (z - a)^n$ and $\sum_{n \ge 1} c_{-n} (z - a)^{-n}$ both converge, and then its sum is the sum of the two sums.
:::

::: lean def:laur-laurent-series
:::

The two parts are the nonnegative part and the negative part of the series. Let $1/R = \limsup |c_n|^{1/n}$ and $r = \limsup |c_{-n}|^{1/n}$, the limits taken over $n \to \infty$. By the formula of Cauchy and Hadamard (@thm:cps-cauchy-hadamard), the nonnegative part converges absolutely for $|z - a| < R$ and diverges for $|z - a| > R$. The negative part is the power series $\sum_{n \ge 1} c_{-n} w^n$ with $w = 1/(z - a)$, and its radius is $1/r$. So it converges absolutely for $|z - a| > r$ and diverges for $|z - a| < r$.

If $r < R$, the Laurent series converges absolutely on the annulus $A(a; r, R)$, and uniformly on each closed annulus $\rho_1 \le |z - a| \le \rho_2$ with $r < \rho_1 \le \rho_2 < R$. Each part has a holomorphic sum, by @thm:cps-holomorphic and the chain rule. So the sum of a Laurent series is holomorphic on its annulus of convergence. Outside the closed annulus it diverges. If $r > R$ it converges nowhere, and if $r = R$ it can converge only on the circle $|z - a| = r$.

::: example ex:laur-geometric (A series with both parts)
The series $\sum_{n \ge 1} z^{-n} 2^{-n} + \sum_{n \ge 0} z^n 3^{-n}$ has $r = 1/2$ and $R = 3$. On the annulus $1/2 < |z| < 3$ both geometric series converge, and the sum is
$$ \frac{1/(2z)}{1 - 1/(2z)} + \frac{1}{1 - z/3} = \frac{1}{2z - 1} + \frac{3}{3 - z} . $$
The sum is a rational function with poles at $1/2$ and $3$, on the two circles that bound the annulus.
:::

## Laurent's theorem

The converse is the main theorem of the section. Each holomorphic function on an annulus is the sum of a Laurent series there. The proof starts from Cauchy's formula for two circles, @eq:cif-annulus, and expands each integral in a geometric series, as Chapter 4 did for one circle. @fig:laur-two-circles shows the two circles.

::: figure fig:laur-two-circles {fig=n5-laur-two-circles width=0.5}
The annulus $A(a; r, R)$ with $r = 1$ and $R = 3$, the circles $C(a, \rho_1)$ and $C(a, \rho_2)$ with $\rho_1 = 1.5$ and $\rho_2 = 2.5$, and a point $z$ with $|z - a| = 2$ between them. On the outer circle $|z - a| / |\zeta - a| = 0.8$, and on the inner circle $|\zeta - a| / |z - a| = 0.75$. Both ratios are less than $1$, so both geometric series converge.
:::

::: theorem thm:laur-laurent (Laurent's theorem) {lean="none: Mathlib has no Laurent expansion on an annulus"}
Let $f$ be holomorphic on the annulus $A = A(a; r, R)$. Then
$$ f(z) = \sum_{n = -\infty}^{\infty} c_n (z - a)^n \quad (z \in A), \qquad c_n = \frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(\zeta)}{(\zeta - a)^{n + 1}} \, d\zeta , $$ {#eq:laur-coefficients}
where $\rho$ is any radius with $r < \rho < R$. The coefficients do not depend on $\rho$. The series converges absolutely on $A$, and uniformly on each closed annulus $\rho_1 \le |z - a| \le \rho_2$ with $r < \rho_1 \le \rho_2 < R$.
:::

::: proof
For each $n$ the function $\zeta \mapsto f(\zeta) (\zeta - a)^{-n - 1}$ is holomorphic on $A$. By @eq:cint-annulus its integrals over two circles in $A$ with centre $a$ are equal, so $c_n$ does not depend on $\rho$.

Let $z \in A$, and choose $\rho_1$ and $\rho_2$ with $r < \rho_1 < |z - a| < \rho_2 < R$. Write $C_1 = C(a, \rho_1)$ and $C_2 = C(a, \rho_2)$. By @eq:cif-annulus, with $a$ in place of $c$,
$$ f(z) = \frac{1}{2\pi i} \oint_{C_2} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \frac{1}{2\pi i} \oint_{C_1} \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$
On $C_2$ let $q_2 = |z - a| / \rho_2 < 1$. The geometric series
$$ \frac{1}{\zeta - z} = \frac{1}{\zeta - a} \cdot \frac{1}{1 - \frac{z - a}{\zeta - a}} = \sum_{n = 0}^{\infty} \frac{(z - a)^n}{(\zeta - a)^{n + 1}} $$
has terms of modulus at most $q_2^n/\rho_2$. Multiply by $f(\zeta)$, which is bounded on $C_2$. The M-test gives uniform convergence on $C_2$, so we may integrate term by term (@prop:cint-uniform-limit). The first integral becomes $\sum_{n \ge 0} c_n (z - a)^n$.

On $C_1$ let $q_1 = \rho_1 / |z - a| < 1$. Now we expand in powers of $(\zeta - a)/(z - a)$:
$$ -\frac{1}{\zeta - z} = \frac{1}{z - a} \cdot \frac{1}{1 - \frac{\zeta - a}{z - a}} = \sum_{m = 1}^{\infty} \frac{(\zeta - a)^{m - 1}}{(z - a)^m} . $$
The terms have modulus at most $q_1^{m-1}/|z - a|$, and the series converges uniformly on $C_1$. Integrate term by term again. The second term becomes
$$ \sum_{m = 1}^{\infty} (z - a)^{-m} \, \frac{1}{2\pi i} \oint_{C_1} f(\zeta) (\zeta - a)^{m - 1} \, d\zeta = \sum_{m = 1}^{\infty} c_{-m} (z - a)^{-m} . $$
So the Laurent series converges to $f(z)$ at each point of $A$. Then its two parts converge on all of $A$, so the radii of the discussion after @def:laur-laurent-series satisfy $1/\limsup |c_n|^{1/n} \ge R$ and $\limsup |c_{-n}|^{1/n} \le r$. Absolute and uniform convergence follow from that discussion.
:::

The formula @eq:laur-coefficients for $n \ge 0$ looks like the formula @eq:cif-coefficients for Taylor coefficients. But $c_n$ is not $f^{(n)}(a)/n!$, since $f$ need not be defined at $a$. If $f$ is holomorphic on the whole disc $D(a, R)$, then for $n \le -1$ the integrand $f(\zeta)(\zeta - a)^{-n-1}$ is holomorphic on the disc, and Cauchy's theorem gives $c_n = 0$. Then the Laurent series is the Taylor series.

## Uniqueness and the size of the coefficients

::: proposition prop:laur-uniqueness (Uniqueness of the Laurent series) {lean="none: needs the uniform convergence of a Laurent series on circles and an integration term by term; the proof is long"}
Let $\sum_{n \in \mathbb{Z}} b_n (z - a)^n$ converge to $f(z)$ at each point of the annulus $A(a; r, R)$. Then $b_n = c_n$ for all $n$, with $c_n$ as in @eq:laur-coefficients.
:::

::: proof
The series converges on $A$, so as above it converges uniformly on each circle $C(a, \rho)$ with $r < \rho < R$. Multiply by $(z - a)^{-k-1}$, which is bounded on the circle, and integrate term by term. By @prop:cint-circle-powers only the term with $n - k - 1 = -1$ gives a nonzero integral, and
$$ \frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(z)}{(z - a)^{k + 1}} \, dz = \sum_{n} b_n \, \frac{1}{2\pi i} \oint_{C(a, \rho)} (z - a)^{n - k - 1} \, dz = b_k . $$
:::

So any method that produces a Laurent series of $f$ on the annulus produces the Laurent series. The next section uses this to compute the series from known power series, without integrals.

The coefficients obey Cauchy's estimates, now for positive and negative $n$.

::: proposition prop:laur-coefficients (Estimates for the coefficients)
Let $f$ be holomorphic on $A(a; r, R)$, let $r < \rho < R$, and let $M(\rho)$ be the largest value of $|f|$ on $C(a, \rho)$. Then for all $n \in \mathbb{Z}$,
$$ |c_n| \le \frac{M(\rho)}{\rho^n} . $$ {#eq:laur-estimate}
:::

::: proof
The circle has the length $2\pi\rho$, and on it $|f(\zeta) (\zeta - a)^{-n-1}| \le M(\rho) \rho^{-n-1}$. Apply the length estimate @thm:cint-estimate to @eq:laur-coefficients.
:::

::: lean prop:laur-coefficients
:::

For $n < 0$ the bound is $M(\rho) \rho^{|n|}$, which is small when $\rho$ is small and $M(\rho)$ stays bounded. This is the idea of Riemann's theorem in @sec:laur-classification.

::: pitfall pit:laur-which-annulus (A function has many Laurent series)
A Laurent series belongs to an annulus, not to a function. The function $1/(z(z - 1))$ has one Laurent series on $0 < |z| < 1$ and another on $|z| > 1$, as the next section shows. Uniqueness holds on each annulus, not across them.
:::

::: check chk:laur-annulus
1. Where does $\sum_{n \in \mathbb{Z}} 2^{-|n|} z^n$ converge? Find its sum.
2. Let $f$ be holomorphic on $A(0; 1, 3)$ with $|f| \le 5$ there. Show that $|c_n| \le 5 \cdot 2^{-n}$ for all $n$.
3. Why can a Laurent series not converge on $|z| < 1$ and also on $|z| > 2$ without converging on $1 < |z| < 2$?
:::
