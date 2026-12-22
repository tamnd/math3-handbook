---
title: De Giorgi's counterexample
---

## An unbounded solution

In Chapter 9 the coefficients were only bounded and measurable, and the solutions were continuous. De Giorgi's own proof is from 1957. Eleven years later he showed that nothing of this is true for systems.

The idea is to couple the components as strongly as possible. For a field $u \colon B_1 \to \mathbb{R}^n$ we add to the energy $|\nabla u|^2$ the square of *one* number, a sum of the entries of $\nabla u$ with weights that depend on the direction of $x$.

::: theorem thm:esy-de-giorgi (De Giorgi's counterexample)
Let $n = N \ge 3$, and for $x \ne 0$ let $\omega = \frac{x}{|x|}$ and
$$ B(x) = (n - 2) I + n \, \omega \otimes \omega , \qquad A(x) \xi = \xi + (B(x) : \xi) \, B(x) , \qquad A_{ij}^{\alpha\beta} = \delta_{ij} \delta_{\alpha\beta} + B_{i\alpha} B_{j\beta} . $$ {#eq:esy-dg-system}
Then $A$ is symmetric, smooth outside of $0$ and bounded, and it satisfies the Legendre condition with
$$ |\xi|^2 \le A(x) \xi : \xi \le \big( 1 + n^2 (n - 1) \big) |\xi|^2 . $$ {#eq:esy-dg-bounds}
Let
$$ u(x) = \frac{x}{|x|^\gamma} , \qquad \gamma = \frac n2 \Big( 1 - \frac{1}{\sqrt{(2n - 2)^2 + 1}} \Big) . $$ {#eq:esy-dg-exponent}
Then $1 < \gamma < \frac n2$, and $u \in H^1(B_1; \mathbb{R}^n)$ is a weak solution of $\operatorname{div}(A \nabla u) = 0$ in $B_1$. It is not bounded.
:::

*Plan.* Away from $0$ everything is smooth. The divergence of the flux is a multiple of $|x|^{-\gamma-1} \omega$, and the factor is a quadratic polynomial in $\gamma$. The number in @eq:esy-dg-exponent is its root. The point $0$ is so small that finite energy is enough to pass over it.

::: proof
*The coefficients.* We have $A \xi : \eta = \xi : \eta + (B : \xi)(B : \eta)$. This is symmetric in $\xi$ and $\eta$, and $|\xi|^2 \le A\xi : \xi \le (1 + |B|^2) |\xi|^2$. Since $I : I = n$ and $I : (\omega \otimes \omega) = |\omega \otimes \omega|^2 = 1$,
$$ |B|^2 = (n-2)^2 n + 2 (n - 2) n + n^2 = n^3 - n^2 = n^2 (n - 1) . $$
*The flux.* Let $r = |x| > 0$. From $\partial_i r = \omega_i$ we get
$$ \nabla u = r^{-\gamma} \big( I - \gamma \, \omega \otimes \omega \big) , \qquad B : \nabla u = r^{-\gamma} \big( (n - 2)(n - \gamma) + n (1 - \gamma) \big) = (n - 1)(n - 2\gamma) \, r^{-\gamma} . $$ {#eq:esy-dg-gradient}
Write $c = (n - 1)(n - 2\gamma)$. Then
$$ A \nabla u = r^{-\gamma} \big( a I + b \, \omega \otimes \omega \big) , \qquad a = 1 + (n - 2) c , \quad b = nc - \gamma . $$
*The divergence.* We have $\sum_i \partial_i (r^{-\gamma} \delta_{i\alpha}) = -\gamma r^{-\gamma - 1} \omega_\alpha$ and $\operatorname{div} \omega = \frac{n-1}{r}$. The derivative of $\omega_\alpha$ and of $r$ in the direction $\omega$ is $0$ and $1$. So
$$ \operatorname{div} \big( r^{-\gamma} ( a I + b \, \omega \otimes \omega ) \big) = r^{-\gamma - 1} \big( -\gamma a + (n - 1 - \gamma) b \big) \, \omega . $$ {#eq:esy-dg-divergence}
Insert $a$ and $b$. The terms without $c$ are $-\gamma - \gamma (n - 1 - \gamma) = -\gamma (n - \gamma)$. The factor of $c$ is $n (n - 1 - \gamma) - \gamma (n - 2) = (n - 1)(n - 2\gamma)$, which is $c$ again. So the bracket is
$$ c^2 - \gamma (n - \gamma) = (n - 1)^2 (n - 2\gamma)^2 - \gamma (n - \gamma) . $$ {#eq:esy-dg-polynomial}
*The exponent.* Let $s = \gamma (n - \gamma)$. Then $(n - 2\gamma)^2 = n^2 - 4s$, and @eq:esy-dg-polynomial is $0$ if and only if
$$ \gamma (n - \gamma) \, \big( (2n - 2)^2 + 1 \big) = n^2 (n - 1)^2 . $$ {#eq:esy-dg-identity}
The smaller root of this equation is the number in @eq:esy-dg-exponent. It is below $\frac n2$. It is above $1$ if $s$ is larger than $1 \cdot (n - 1)$, because $\gamma \mapsto \gamma (n - \gamma)$ increases on $[0, \frac n2]$. This means $n^2 (n - 1) > (2n - 2)^2 + 1$, or $(n - 1)(n - 2)^2 > 1$, and it is true for $n \ge 3$.

*The point $0$.* By @eq:esy-dg-gradient $|\nabla u|^2 = r^{-2\gamma} \big( n - 1 + (1 - \gamma)^2 \big)$, and $2\gamma < n$. So $\nabla u$ is square integrable, and $u \in H^1(B_1; \mathbb{R}^n)$ by @prop:esb-powers for the components and their derivatives outside of $0$. If $\varphi \in C_c^\infty(B_1; \mathbb{R}^n)$ is $0$ near the point $0$, we integrate by parts and get $\int A \nabla u : \nabla \varphi \, dx = 0$. These $\varphi$ are dense in $H_0^1(B_1; \mathbb{R}^n)$ (@exr:esb-point-capacity), and the integral is continuous in $\varphi$.

Finally $|u(x)| = |x|^{1 - \gamma} \to \infty$ as $x \to 0$.
:::

::: example ex:esy-dg-numbers (The exponent in low dimensions)
The table has $\gamma$, the room $n - 2\gamma$ that is left in the energy, and the largest value $a_1$ of the form on unit matrices.

| $n$ | $\gamma$ | $n - 2\gamma$ | $a_1$ |
| --- | --- | --- | --- |
| $3$ | $1.1362$ | $0.7276$ | $19$ |
| $4$ | $1.6712$ | $0.6576$ | $49$ |
| $5$ | $2.1899$ | $0.6202$ | $101$ |

For $n = 3$ the length $|u| = |x|^{-0.1362}$ grows slowly. It is $2.56$ for $|x| = 10^{-3}$ and $6.56$ for $|x| = 10^{-6}$. For large $n$ it grows as fast as finite energy allows, up to a power $r^{1/4}$: the number $n - 2\gamma = n / \sqrt{(2n-2)^2 + 1}$ goes to $\frac12$ (@fig:esy-exponent).
:::

::: figure fig:esy-de-giorgi {fig=n11-esy-de-giorgi width=0.95}
De Giorgi's solution $u = x \, |x|^{-\gamma}$ for $n = 3$. (a) The field on a plane through $0$. The arrows point away from $0$ and become longer near it. (b) The length $|u| = r^{1 - \gamma}$ against $r = |x|$, with $\gamma = 1.1362$. The dashed line is $|x|$, a smooth field with the same values for $r = 1$.
:::

::: figure fig:esy-exponent {fig=n11-esy-exponent width=0.75}
The exponent $\gamma$ of @eq:esy-dg-exponent for $n = 2, \dots, 8$. The upper line is $\frac n2$, the limit for finite energy. The lower line is $1$, the limit for bounded solutions. For $n = 2$ the point is below $1$.
:::

## What the example says

On the sphere $\partial B_1$ we have $u(x) = x$. The form of $A$ is symmetric and positive, and the proof of @prop:ewk-minimum goes through for such systems. So $u$ is the only minimizer of
$$ \int_{B_1} \Big( |\nabla v|^2 + (B(x) : \nabla v)^2 \Big) dx \qquad \text{over all } v \in H^1(B_1; \mathbb{R}^n) \text{ with } v - x \in H_0^1(B_1; \mathbb{R}^n) . $$ {#eq:esy-dg-energy}
The integrand is a convex quadratic form of $\nabla v$, and the boundary values are as smooth as possible. There is no other solution to choose. The minimizer is infinite at one point.

::: remark rem:esy-where (Where the proofs of Chapter 9 break)
Both proofs test the equation with functions such as $\zeta^2 (u - k)_+$. For a system we can test with $\varphi = \zeta^2 (u^1 - k)_+ e_1$, which has only the first component. Then $A \nabla u : \nabla \varphi$ is
$$ \sum_i (A \nabla u)_i^1 \, \partial_i \varphi^1 = \sum_i \Big( \sum_j A_{ij}^{11} \, \partial_j u^1 + \sum_{\beta \ge 2} \sum_j A_{ij}^{1\beta} \, \partial_j u^\beta \Big) \, \partial_i \varphi^1 . $$
The first sum is what we had for one equation. The second one contains the gradients of the other components on the set $\{ u^1 > k \}$, where nothing says that they are small. The test with $\zeta^2 (u - m)$ was harmless, since it used all components together. It gives Caccioppoli's inequality for balls, but not for level sets.
:::

If the coupling is weak, there is no problem. The next remark makes this precise, and it shows once more how useful constant coefficients are.

::: remark rem:esy-close (Coefficients close to a constant)
Let $a > 0$, $0 < \gamma < 1$, and let $|A(x) \xi - a \xi| \le \varepsilon a |\xi|$ for all $\xi$ and almost all $x \in U$. If $\varepsilon$ is small, depending only on $n$, $N$ and $\gamma$, then every weak solution of $\operatorname{div}(A \nabla u) = 0$ is Hölder continuous with the exponent $\gamma$ on compact sets. To see this, write $-\operatorname{div}(a \nabla u) = -\operatorname{div} F$ with $F = a \nabla u - A \nabla u$. By @eq:esy-comparison-size, after division by $a$,
$$ \int_{B_r} |\nabla u|^2 \, dx \le C \Big( \Big( \frac rR \Big)^n + \varepsilon^2 \Big) \int_{B_R} |\nabla u|^2 \, dx . $$
Now @lem:esc-iteration with $b = n - 2 + 2\gamma$ bounds the left side by $C' r^{n - 2 + 2\gamma}$, and Poincaré's inequality and @thm:esc-campanato give the claim. So in every example like De Giorgi's the ratio $\frac{a_1}{a_0}$ has to be away from $1$.
:::

For $n = 2$ the formula gives $\gamma = 0.5528 < 1$. Then $|u| = |x|^{0.4472}$ is Hölder continuous. This is no accident, as we will see in @sec:esy-plane.

::: check chk:esy-counterexample
1. Verify @eq:esy-dg-identity for $n = 3$ and $\gamma = 1.1362$.
2. The larger root of @eq:esy-dg-identity is $n - \gamma$. Why does $x \, |x|^{-(n - \gamma)}$ not contradict the uniqueness of the minimizer?
3. Is $A$ in @eq:esy-dg-system continuous at $0$?
4. For which exponents $p$ is $\nabla u \in L^p(B_1)$, if $n = 3$? Compare with @thm:ecz-meyers.
:::
