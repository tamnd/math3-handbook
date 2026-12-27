---
title: Exercises
---

::: exercise exr:whop-one-sided {level=1}
Let $c \in \mathbb{C}$, and let $k(x) = c \, e^{-x}$ for $x > 0$ and $k(x) = 0$ for $x < 0$.

1. Find the symbol for $c = 1$. Does it have a zero on the real line?
2. For which $c$ does the symbol have no real zero? Find the winding number for these $c$.
:::

::: exercise exr:whop-check-solution {level=1}
Let $u(x) = 4 - 2e^{-x/2}$ and $x \ge 0$.

1. Compute $\int_0^x e^{-(x-y)} u(y) \, dy$ and $\int_x^\infty e^{x - y} u(y) \, dy$.
2. Conclude that $u$ satisfies @eq:whop-opening with $\lambda = \frac38$ at each $x \ge 0$.
:::

::: exercise exr:whop-winding {level=1}
Let $t(\omega) = \frac{\omega - i}{\omega + i}$.

1. Write $t(\omega) = a + ib$ with real $a$ and $b$. Follow the point $t(\omega)$ for $\omega = -\infty, -1, 0, 1, \infty$, and find the winding number of $t$ from this.
2. Find the winding numbers of $\frac{\omega - 2i}{\omega + 3i}$, $\frac{(\omega - i)(\omega - 2i)}{(\omega + i)^2}$ and $\frac{(\omega + i)(\omega - 3i)}{(\omega - i)(\omega - 2i)}$.
:::

::: exercise exr:whop-read-factors {level=1}
Let $\sigma(\omega) = \frac{\omega^2 + 4}{\omega^2 + 1}$.

1. Find $\sigma_+$ and $\sigma_-$ and the functions $\gamma_+$ and $\gamma_-$ of @eq:whop-gamma.
2. Which kernel $k$ has this symbol?
3. Find the solution of $W_\sigma u = 1$. Compare $u(0)$ and $u(\infty)$ with @prop:whop-constant.
:::

::: exercise exr:whop-exponential-source {level=2}
Let $\kappa = 0$, and let $g(x) = e^{-ax}$ with $a > 0$.

1. Show that $W_{1/\sigma_-} g = \frac{g}{\sigma_-(-ia)}$. Conclude that the solution of $W_\sigma u = g$ has the transform
$$ \hat u(\omega) = \frac{1}{\sigma_-(-ia)} \cdot \frac{i}{(\omega + ia) \, \sigma_+(\omega)} . $$
2. Let $k(x) = \frac38 e^{-|x|}$ and $a = 1$. Find $u$, and check it with @eq:whop-boundary-problem.
3. Let $k(x) = \frac38 e^{-|x|}$ and $a = \frac12$. Find $u$.
:::

::: exercise exr:whop-product {level=2}
Let $\sigma = \alpha + \hat f$ and $\tau = \beta + \hat g$ be in $\mathcal{W}$.

1. Let $f = 0$ on $(0, \infty)$. Write $W_\sigma W_\tau u$ with a double integral, and prove $W_\sigma W_\tau = W_{\sigma\tau}$ without the operators $E$, $R$ and $Q$ of @lem:whop-product.
2. Let $S = W_t$ and $S' = W_{1/t}$. Compute $S S' u$ for $u \in L^p(0, \infty)$, and show that $I - SS'$ is a projection onto the space of the multiples of $e^{-x}$.
:::

::: exercise exr:whop-one-sided-kernel {level=2}
Let $k = 0$ on $(-\infty, 0)$, and let $\sigma = 1 - \hat k$ have no zero on $\mathbb{R}$.

1. Show that $W_\sigma u = g$ is a Volterra equation. Conclude that $\kappa \ge 0$.
2. Show that $\kappa = 0$ if and only if $\sigma$ has no zero in the upper half-plane. Compare with @thm:volt-paley-wiener.
3. Let $\kappa > 0$. For $g \in L^p(0, \infty)$ the Volterra equation has a solution that is integrable on bounded intervals. When is it in $L^p(0, \infty)$?
:::

::: exercise exr:whop-null-functions {level=2}
Let $\sigma(\omega) = \frac{\omega + i}{\omega - i}$.

1. Write down $W_\sigma$. Find its null space in $L^p(0, \infty)$ with a differential equation.
2. Find all solutions of $W_\sigma u = e^{-2x}$.
3. Find the null space for the symbol $\frac{\omega + 2i}{\omega - i}$.
:::

::: exercise exr:whop-line-zero {level=2}
Let $k(x) = \frac12 e^{-|x|}$, so $\sigma(\omega) = \frac{\omega^2}{\omega^2 + 1}$ is 0 at the one point $\omega = 0$. We consider the equation $u - k * u = g$ on the whole line.

1. Show that $C_\sigma$ is injective on $L^2(\mathbb{R})$ and not injective on $L^\infty(\mathbb{R})$.
2. Let $g \in L^1 \cap L^2$. Show that if there is a solution $u \in L^2(\mathbb{R})$, then $\int g \, dx = 0$.
3. Let $g$ be continuous with compact support and $\int g \, dx = 0$. Show that $u(x) = g(x) - \frac12 \int_{-\infty}^\infty |x - y| \, g(y) \, dy$ is a bounded solution. When is it in $L^2(\mathbb{R})$?
:::

::: exercise exr:whop-oscillation {level=2}
Let $\lambda = 1$ in @eq:whop-opening.

1. Show that $\sin x + \cos x$ is a solution of the equation without the term 1.
2. Find all bounded solutions of @eq:whop-opening.
3. Show that the equation without the term 1 has no solution $u \ne 0$ in $L^p(0, \infty)$ with $p < \infty$.
4. For $\lambda > \frac12$ write the wave @eq:whop-opening-wave as $c \sin(\beta(x + x_0))$ with $0 < \beta x_0 < \frac\pi2$. The wave would be 0 at the point $-x_0$ outside the half-line. Find $x_0$ and its limit for $\lambda \to \frac12$.
:::

::: exercise exr:whop-milne-loss {level=2}
Let $E_1(x) = \int_1^\infty e^{-xs} \, \frac{ds}{s}$ and $0 < c < 1$. Let $k(x) = \frac c2 E_1(|x|)$.

1. Derive $\sigma(\omega) = 1 - c \, \frac{\arctan \omega}{\omega}$ with @eq:whop-two-transforms. Which theorem allows the change of the order?
2. Show that $\kappa = 0$. Find $u(0)$ and $u(\infty)$ for the solution of $W_\sigma u = 1$, and their values for $c = 0.9$.
3. Show that $\sigma$ has exactly one zero $\omega = -i\eta$ with $0 < \eta < 1$. Compute $\eta$ for $c = 0.9$.
:::

::: exercise exr:whop-milne-edge {level=3}
Let $k(x) = \frac12 E_1(|x|)$, and let $J$ be the solution @eq:whop-milne-solution of Milne's equation. We find $J(0)$ again, now without the factors.

1. Show that $J'(x) = J(0) \, k(x) + \int_0^\infty k(x - y) \, J'(y) \, dy$ for almost all $x > 0$.
2. For $X > 0$ let
$$ D(X) = \int_0^X \int_X^\infty k(x - y) \, \big( J'(y) \, J(x) - J'(x) \, J(y) \big) \, dx \, dy . $$
Multiply part 1 by $J(x)$ and integrate, to show that $D(X) = J(0) \int_0^X k(x) \, J(x) \, dx$.
3. For large $x$ we have $J(x) \approx x + q$ and $J'(x) \approx 1$. Put these in $D(X)$, and find the limit of $D(X)$. Conclude that $J(0)^2 = \int_0^\infty s^2 \, k(s) \, ds = \frac13$.
4. Justify the limit in part 3. *Hint: Consider the mean of $D(X)$ over $Y < X < Y + 1$.*
:::

::: exercise exr:whop-small-kernel {level=3}
Let $\sigma = 1 - \hat k$ with $k \in L^1(\mathbb{R})$.

1. Let $\lVert k \rVert_1 < 1$. Show that $\sigma$ has no zero and $\kappa = 0$, from the curve of $\sigma$.
2. Prove the same without the curve, with the Neumann series and @thm:whop-krein.
3. Let $\lVert k \rVert_1 < 1$. Write $\log \sigma_+$ with the functions $k$, $k * k$, $k * k * k$, ...
4. Show that the number 1 is the best one: for each $\varepsilon > 0$ there is a kernel with $\lVert k \rVert_1 = 1 + \varepsilon$ and $\kappa = 1$.
5. Let $k \ge 0$ and $\int k \, dx = 1$. Show that $\omega = 0$ is the only zero of $\sigma$ on $\mathbb{R}$.
:::

::: exercise exr:whop-even-index {level=3}
Let $k \in L^1(\mathbb{R})$ be even, and let $\sigma$ have no zero on $\mathbb{R}$.

1. Let $k$ be real. Show that $\sigma > 0$ on $\mathbb{R}$ and $\kappa = 0$.
2. Let $k$ have complex values. Show that $\kappa = 0$ is still true.
3. Give a real kernel for which $\sigma$ has no zero and $\kappa \ne 0$.
4. Let $k$ be real, but not even. Show that the curve $\sigma(\mathbb{R})$ is symmetric about the real axis. Conclude that $\kappa$ is even if $\sigma(0) > 0$ and odd if $\sigma(0) < 0$.
:::

::: exercise exr:whop-square-root {level=3}
Consider the mixed problem for Laplace's equation: $\Delta u = 0$ for $y > 0$, with $u(x, 0) = \frac{1}{1 + x}$ for $x > 0$ and $\partial_y u(x, 0) = 0$ for $x < 0$.

1. Put $x + iy = \zeta^2$ with $\zeta = \xi + i\eta$ and $U(\xi, \eta) = u(x, y)$. Which problem does $U$ solve in the quadrant $\xi > 0$, $\eta > 0$?
2. Extend $U$ to the half-plane $\eta > 0$, and find $U$ and $u$.
3. Find the boundary value for $x < 0$ and the flux $-\partial_y u(x, 0)$ for $x > 0$. How does the flux behave at the point 0, and what is the total flux?
4. Show that $u$ is the only bounded solution that is continuous for $y \ge 0$ and has continuous first derivatives up to the edge for $x < 0$. Give a second solution that is not bounded.
:::

::: exercise exr:whop-milne-source {level=3}
A beam of light falls on the edge of a star from outside, at a right angle to the edge. The first absorption is at the depth $x$ with the density $e^{-x}$. So we look for solutions of
$$ u(x) = e^{-x} + \tfrac12 \int_0^\infty E_1(|x - y|) \, u(y) \, dy , \qquad x > 0 . $$

1. Let $\tau_+$ and $\gamma$ be as in @lem:whop-milne-symbol, and $A = \frac{2}{\tau_+(i)}$. Show that $u(x) = A \big( 1 + \int_0^x \gamma(t) \, dt \big)$ is a bounded solution. *Hint: Go through Step 4 of the proof of @thm:whop-milne, and use $\frac{\omega}{\omega^2 + 1} = \frac12 \big( \frac{1}{\omega + i} + \frac{1}{\omega - i} \big)$.*
2. Find all solutions with $|u(x)| \le c(1 + x)$.
3. Find $u(0)$ and $u(\infty)$ with the function $H$ of @eq:whop-hopf-formula, and compute them with the package `examples/N24/wienerhopf`.
:::

::: exercise exr:whop-closed-range {level=4}
Let $k \in L^1(\mathbb{R})$, and let $\sigma = 1 - \hat k$ have a zero $\omega_0 \in \mathbb{R}$. Show that the range of $W_\sigma$ on $L^2(0, \infty)$ is not closed. One way has these steps.

1. Let $W_{\tilde\sigma}$ be the operator with the kernel $k(-x)$. Let $u$ be in the null space of $W_\sigma$, and $v$ in the null space of $W_{\tilde\sigma}$. Extend both by 0, and show that $\sigma(\omega) \, \hat u(\omega) \, \hat v(-\omega) = 0$ for almost all $\omega$. *Hint: What do you know of $C_\sigma u$ and $C_{\tilde\sigma} v$ on the two half-lines?*
2. Show that $u = 0$ or $v = 0$. *Hint: Show that $\hat u(\omega) \, \overline{\hat v(-\omega)}$ has compact support. This is the transform of $u * \bar v$.*
3. Let $W_\sigma$ be injective. Use @lem:whop-almost-null to show that its range is not closed.
4. Let $W_{\tilde\sigma}$ be injective. Show that the range of $W_\sigma$ is dense, but that $W_\sigma$ is not onto.
:::

::: exercise exr:whop-gauss {level=2 compute=true}
Let $k(x) = \frac{1}{2\sqrt{2\pi}} \, e^{-x^2/2}$, half of the density of the normal law.

1. Find $\sigma$, and show that $\kappa = 0$.
2. Compute $\sigma_+$ at $\omega = 0$, $i$ and 1 with @alg:whop-factors and $n = 64$, 256 and 1024 points. Check $\sigma_+(0)$ and $|\sigma_+(1)|$ with exact values.
3. The steps of a random walk have the normal law, and before each step the walk stops with the probability $\frac12$. It starts at $x \ge 0$ and ends when it goes below 0. Find the mean number $u(x)$ of points that it visits, for $x = 0$ and for $x \to \infty$. Compute $u(1)$ with the function `Cut` of the package for a long interval.
:::

::: exercise exr:whop-lean {level=2 lean=true}
Prove in Lean that $u(x) = 4 - 2e^{-x/2}$ solves the equation of @sec:whop-opening. For $x \ge 0$ show:

1. $\int_0^x e^{-(x - y)} \, u(y) \, dy = 4 - 4e^{-x/2}$;
2. $\int_x^\infty e^{-(y - x)} \, u(y) \, dy = 4 - \frac43 e^{-x/2}$;
3. $1 + \frac38 \int_0^\infty e^{-|x - y|} \, u(y) \, dy = u(x)$.
:::

## Talk about it

1. On the whole line one asks only whether $\sigma$ has a zero. On the half-line one asks also how often its curve goes around 0. Where does this second question come from? Explain it to a friend with the particle of @sec:whop-opening.
2. A computer solves the cut equation on $(0, T)$, not the equation on $(0, \infty)$. It always gives some answer. What would you check before you trust it?
3. In the mixed problem and in Milne's problem we had to choose a class of functions before the answer was unique. Is this choice a weakness of the method, or does it say something about the problem?
