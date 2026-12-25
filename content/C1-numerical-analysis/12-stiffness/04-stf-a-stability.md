---
title: A-stability and L-stability
---

A stiff problem has eigenvalues $\lambda$ with large negative real parts, and we want to choose $h$ by accuracy only. Then $h \lambda$ can be anywhere in the left half plane, and the method should be stable there. Dahlquist named this property in 1963 [@dahlquist1963].

::: definition def:stf-a-stable (A-stable method)
A method is **A-stable** if its region of absolute stability contains the closed left half plane:
$$ \mathbb{C}^{-} = \{ z \in \mathbb{C} : \operatorname{Re} z \le 0 \} \subseteq \mathcal{S} . $$
:::

::: lean def:stf-a-stable
:::

By @prop:stf-linear-system, an A-stable Runge-Kutta method applied to $y' = J y$ with a diagonalizable $J$ whose eigenvalues have $\operatorname{Re} \lambda_i \le 0$ gives $\lVert y_n \rVert_2 \le \kappa(V) \lVert y_0 \rVert_2$ for every $h > 0$. No step size restriction comes from stability.

## Implicit Euler and the trapezoidal method

::: proposition prop:stf-trapezoid-a-stable (Two A-stable methods)
The implicit Euler method and the trapezoidal method are A-stable. The region of the trapezoidal method is exactly $\mathbb{C}^{-}$, and the region of implicit Euler is the outside of the disc $\lvert z - 1 \rvert < 1$.
:::

::: proof
For implicit Euler, $\lvert R(z) \rvert = 1/\lvert 1 - z \rvert \le 1$ if and only if $\lvert z - 1 \rvert \ge 1$, and every $z$ with $\operatorname{Re} z \le 0$ has $\lvert z - 1 \rvert \ge 1$. For the trapezoidal method,
$$ \lvert R(z) \rvert = \frac{\lvert 2 + z \rvert}{\lvert 2 - z \rvert} = \frac{\lvert z - (-2) \rvert}{\lvert z - 2 \rvert} , $$
which is at most 1 exactly when $z$ is at least as close to $-2$ as to $2$, that is when $\operatorname{Re} z \le 0$.
:::

::: lean prop:stf-trapezoid-a-stable
:::

Explicit methods cannot do this. The reason is simple: their stability functions are polynomials, and a nonconstant polynomial is unbounded.

::: theorem thm:stf-explicit-not-a-stable (Explicit methods are not A-stable)
The region of absolute stability of a consistent explicit Runge-Kutta method, or of a consistent zero-stable explicit linear multistep method, is bounded. In particular no such method is A-stable.
:::

::: proof
For an explicit Runge-Kutta method, $R$ is a polynomial by @thm:stf-stability-function, and $R(z) = 1 + z + O(z^{2})$ since the method has order at least 1. So $R$ is not constant, and $\lvert R(z) \rvert \to \infty$ as $\lvert z \rvert \to \infty$. Then $\lvert R(z) \rvert > 1$ outside some disc, and $\mathcal{S}$ lies in this disc.

For an explicit multistep method, $\beta_k = 0$ and $\alpha_k = 1$, so $\rho - z \sigma$ has degree $k$ and the leading coefficient 1 for every $z$. Consistency gives $\sigma(1) = \rho'(1)$, and zero-stability makes the root 1 of $\rho$ simple, so $\sigma(1) \ne 0$. Let $\beta_m \ne 0$ be the nonzero coefficient of $\sigma$ with the largest index $m$; then $m < k$. The coefficient of $\zeta^{m}$ in $\rho - z \sigma$ is $\alpha_m - z \beta_m$. By the formulas of Vieta it equals, up to sign, the sum of the products of $k - m$ of the $k$ roots. If all roots lay in the closed unit disc, this sum would have the size at most $\binom{k}{m}$. But $\lvert \alpha_m - z \beta_m \rvert \to \infty$ as $\lvert z \rvert \to \infty$. So for large $\lvert z \rvert$ some root lies outside the disc, and $z \notin \mathcal{S}$.
:::

::: lean thm:stf-explicit-not-a-stable
:::

## The maximum principle test

To check A-stability of a rational $R$ we need not test every point of the half plane. The boundary is enough.

::: proposition prop:stf-maximum-principle (Test on the imaginary axis) {lean="none: the proof needs the maximum modulus principle for a rational function on the left half plane, and it is long"}
A Runge-Kutta method with the stability function $R$ is A-stable if and only if $R$ has no pole in $\mathbb{C}^{-}$ and $\lvert R(i y) \rvert \le 1$ for all real $y$.
:::

::: proof
If the method is A-stable, then $\lvert R \rvert \le 1$ on $\mathbb{C}^{-}$, so $R$ has no pole there, and the imaginary axis lies in $\mathbb{C}^{-}$. Conversely, let the two conditions hold. Then $R$ is holomorphic on an open set that contains $\mathbb{C}^{-}$. Since $R$ is rational, the limit $R(\infty) = \lim_{\lvert z \rvert \to \infty} R(z)$ exists in $\mathbb{C} \cup \{ \infty \}$, and $\lvert R(\infty) \rvert = \lim_{y \to \infty} \lvert R(i y) \rvert \le 1$. Let $\varepsilon > 0$, and choose $r$ so large that $\lvert R(z) \rvert \le 1 + \varepsilon$ for $\lvert z \rvert \ge r$. On the closed half disc $\{ \lvert z \rvert \le r , \ \operatorname{Re} z \le 0 \}$ the maximum modulus principle bounds $\lvert R \rvert$ by its maximum on the boundary. This maximum is at most $1 + \varepsilon$: on the segment of the imaginary axis it is at most 1, and on the arc at most $1 + \varepsilon$. Since $\varepsilon$ and $r$ are arbitrary, $\lvert R(z) \rvert \le 1$ on $\mathbb{C}^{-}$.
:::

For the Gauss method with two stages of @sec:stf-implicit-rk, $R(z) = (1 + z/2 + z^{2}/12)/(1 - z/2 + z^{2}/12)$. The denominator has the roots $3 \pm i \sqrt{3}$, in the right half plane. On the imaginary axis the numerator at $i y$ is the complex conjugate of the denominator at $i y$, so $\lvert R(i y) \rvert = 1$. By @prop:stf-maximum-principle the method is A-stable, of order 4.

## L-stability

A-stability does not by itself make the fast components disappear. The trapezoidal method has $R(z) \to -1$ as $z \to -\infty$. On a component with $h \lambda = -1000$ it multiplies the error by $R(-1000) = -0.996$ at each step: the error changes sign at each step and decays slowly, while the exact component is gone after one step. Implicit Euler has $R(-1000) = 1/1001$.

::: definition def:stf-l-stable (L-stable method)
A Runge-Kutta method is **L-stable** if it is A-stable and $\lim_{z \to \infty} R(z) = 0$.
:::

::: lean def:stf-l-stable
:::

Implicit Euler is L-stable. The trapezoidal method and all Gauss methods are not. @fig:stf-l-stability compares $\lvert R(-x) \rvert$ with $e^{-x}$ for four methods. For $x \le 1$ all four agree with the exponential, and they differ for large $x$, where only the L-stable methods damp. The damping of an L-stable method can be weak at moderate $x$: Radau IIA of order 5 has $R(z) \approx -3/z$, larger than the value $1/(1 + x)$ of implicit Euler for $x > 15$, but it tends to 0.

::: figure fig:stf-l-stability {fig=c1-stf-l-stability width=0.8}
$\lvert R(-x) \rvert$ for $0.1 \le x \le 10^{4}$ on logarithmic scales, with $e^{-x}$ (grey). Implicit Euler gives $1/(1 + x)$, and Radau IIA of order 5 decays like $3/x$. The trapezoidal method vanishes at $x = 2$ and then tends to 1. The Gauss method of order 4 has its smallest value $0.072$ at $x = 3.46$ and then tends to 1.
:::

## A($\alpha$)-stability

For the multistep methods the second barrier of @sec:stf-second-barrier rules out A-stability above order 2. O. Widlund proposed a weaker property [@widlund1967]. Many stiff problems have eigenvalues near the negative real axis, so a sector around it is often enough.

::: definition def:stf-a-alpha (A(α)-stable method)
Let $0 < \alpha \le \pi/2$. A method is **A(α)-stable** if its region contains the sector $\{ z \ne 0 : \lvert \arg(-z) \rvert \le \alpha \}$.
:::

::: lean def:stf-a-alpha
:::

A-stability is A($\pi/2$)-stability. In @fig:stf-bdf-regions the dashed rays mark the largest such sector for BDF1 to BDF6. The angle is the smallest value of $\lvert \arg(-z) \rvert$ over the points $z$ of the boundary locus that lie in the left half plane. BDF1 and BDF2 are A-stable, and BDF3 to BDF6 have $\alpha = 86.03°$, $73.35°$, $51.84°$ and $17.84°$. A small $\alpha$ is a real limit: an eigenvalue with $\arg(-\lambda)$ near $90°$, as for a lightly damped oscillation, may be unstable with BDF6 for a moderate step.

::: pitfall pit:stf-a-stable-not-enough (A-stable is not the same as good)
An A-stable method does not grow on stiff linear problems, but it may still give poor answers. With the trapezoidal method and a large step, the fast components flip sign at each step and decay slowly, as in @fig:stf-l-stability. A solver for stiff problems needs strong damping at infinity, an L-stable method, or a smoother start.
:::

::: check chk:stf-a-stability
1. Find $\lvert R(i y) \rvert$ for implicit Euler. Is the method L-stable?
2. Show that the $\theta$-method $y_{n + 1} = y_n + h ((1 - \theta) f_n + \theta f_{n + 1})$ has $R(z) = (1 + (1 - \theta) z)/(1 - \theta z)$, and find $R(\infty)$.
3. A system has the eigenvalues $-10^{4}$ and $-1 \pm 100 i$. Is BDF5 stable on it for every $h > 0$?
:::
