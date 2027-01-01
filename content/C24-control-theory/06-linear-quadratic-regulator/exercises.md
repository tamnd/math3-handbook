---
title: Exercises
---

In the exercises in continuous time, the controls are the functions in $L^2([0, T], \mathbb{R}^m)$ for a horizon $T$, as in @sec:lqrg-finite, and the functions in $L^2_{\mathrm{loc}}([0, \infty), \mathbb{R}^m)$ for the interval $[0, \infty)$, as in @sec:lqrg-infinite.

::: exercise exr:lqrg-scalar-horizon {level=1}
Let $x' = x + u$ with $q = 3$, $r = 1$ and $S = 0$ on $[0, T]$. With $\tau = T - t$, show that the solution of @eq:lqrg-riccati is $p = 3 (1 - e^{-4\tau}) / (1 + 3 e^{-4\tau})$. Find the optimal law and its limit as $T \to \infty$.
:::

::: exercise exr:lqrg-price-of-law {level=1}
For the double integrator with $\rho = 1$, find the price of the law $u = -x_1 - 2 x_2$ from each start by @lem:lqrg-lyapunov. Compare it from $x(0) = (1, 0)$ with the least price $\sqrt2$.
:::

::: exercise exr:lqrg-integrator {level=1}
Let $x' = u$ with $q = 4$ and $r = 1$ on $[0, \infty)$. Find $p$, the optimal gain and the closed loop.
:::

::: exercise exr:lqrg-fibonacci {level=1}
Let $x_{k+1} = x_k + u_k$ with $q = r = 1$. Show that $\mathcal{F}(p) = (1 + 2p)/(1 + p)$. Compute $\mathcal{F}^k(0)$ for $k = 1, \dots, 4$, find their limit, the optimal gain and the closed loop.
:::

::: exercise exr:lqrg-monotone {level=2}
Let the data be constant and $S = 0$. Let $P$ solve @eq:lqrg-riccati on $[0, T]$, put $F(t) = A - G P(t)$ with $G = B R^{-1} B^{\mathsf T}$, and let $\Psi$ solve $\Psi'(t) = -\Psi(t) F(t)$ with $\Psi(T) = I$. Show that $W = P'$ solves $-W' = F^{\mathsf T} W + W F$ with $W(T) = -Q$, and that $P'(t) = -\Psi(t)^{\mathsf T} Q \Psi(t)$. Conclude that $P(t) \succeq P(t')$ for $t \le t'$. Show also that $\Psi(t) x(t) = x(T)$ for each solution of $x' = F x$.
:::

::: exercise exr:lqrg-jordan {level=2}
Let $H \in \mathbb{R}^{2n \times 2n}$ be a Hamiltonian matrix. By @prop:lqrg-pairs, $H$ is similar to $-H^{\mathsf T}$. Show that for each eigenvalue $\lambda$ and each $j \ge 1$, the Jordan form of $H$ has as many blocks of size $j$ for $\lambda$ as for $-\lambda$.
:::

::: exercise exr:lqrg-cross-term {level=2}
Let $(A, B)$ be stabilizable, and let the price be $\int_0^\infty (x^{\mathsf T} Q x + 2 x^{\mathsf T} N u + u^{\mathsf T} R u) \, dt$, where $R \succ 0$ and the matrix with the blocks $Q$, $N$, $N^{\mathsf T}$, $R$ is positive semidefinite. Put $u = v - R^{-1} N^{\mathsf T} x$. Show that this gives a problem of @sec:lqrg-infinite for $v$, and write the Riccati equation and the optimal law for $u$.
:::

::: exercise exr:lqrg-tracking {level=2}
Let $x' = x + u$, and let the target be the constant $r = 2$. Find the constant control $u_r$ that holds $x = 2$. Show that the price $\int_0^\infty ((x - 2)^2 + u^2) \, dt$ is infinite for each control with $x(t) \to 2$. Find the law that minimizes $\int_0^\infty ((x - 2)^2 + (u - u_r)^2) \, dt$.
:::

::: exercise exr:lqrg-free-mode {level=2}
Let $A = \operatorname{diag}(1, -1)$, $B = I_2$, $R = I_2$ and $Q = \operatorname{diag}(0, 1)$. Find all symmetric solutions of @eq:lqrg-are. Which one does @thm:lqrg-infinite give, and which one is stabilizing? Which condition of @thm:lqrg-detectable fails?
:::

::: exercise exr:lqrg-half {level=2}
Let $(A, B)$ be stabilizable, $Q \succ 0$ and $K$ the optimal gain. Show that $A + \frac12 B K$ is Hurwitz. Check this for the example of @ex:lqrg-margin-sharp with $q > 0$, and find the gain margin there.
:::

::: exercise exr:lqrg-compute {level=2 compute=true}
Use the Go package of this chapter.

1. Run Kleinman's method for the broom of @ex:lqrg-broom with $\rho = 1$ from the gains of @ex:stbz-cart-gains for the roots $-1, -1, -2, -2$. Print the Frobenius norm of $P_i - P$ for $i = 0, \dots, 5$, and check that the number of correct digits doubles.
2. For @ex:lqrg-descent-scalar, run gradient descent from $k_0 = -2.5$ with the steps $\eta = 0.001, 0.002, \dots$. Find the first step on this grid for which an iterate leaves $\mathcal{S}$. For $\eta = 0.05$, compare the ratio of two errors near $k^*$ with $1/(1 - \eta C''(k^*))^2$.
:::

::: exercise exr:lqrg-one-step {level=2}
Let $x_{k+1} = 2 x_k + u_k$ with $q = r = 1$, the horizon $N = 1$ and the end price $s x_1^2$ with $s \ge 0$. Minimize $x_0^2 + u_0^2 + s x_1^2$ directly, and check the result against @prop:lqrg-discrete-finite. What happens as $s \to \infty$?
:::

::: exercise exr:lqrg-largest {level=3}
Let $P$ be a stabilizing solution of @eq:lqrg-are and $X$ any symmetric solution. Put $D = P - X$ and $A_P = A - G P$. Show that $A_P^{\mathsf T} D + D A_P = -D G D$, and conclude that $X \preceq P$. So the stabilizing solution is the largest symmetric solution. Check this on @exr:lqrg-free-mode.
:::

::: exercise exr:lqrg-discount {level=3}
Let $(A, B)$ be stabilizable and $\delta > 0$, and let the price be $\int_0^\infty e^{-\delta t} (x^{\mathsf T} Q x + u^{\mathsf T} R u) \, dt$. Put $z = e^{-\delta t/2} x$ and $v = e^{-\delta t/2} u$. Show that the problem becomes that of @sec:lqrg-infinite with $A - \frac{\delta}{2} I$ in place of $A$. For $x' = x + u$ with $q = r = 1$, find the optimal law, and the numbers $\delta$ for which $u = 0$ has a finite price.
:::

::: exercise exr:lqrg-sdp {level=3}
Let $(A, B)$ be stabilizable and $(Q, A)$ detectable, and let $P$ be the solution of @thm:lqrg-infinite.

1. Let $R \succ 0$, and let $M$ be symmetric. Show that the block matrix with the blocks $M$, $N$, $N^{\mathsf T}$, $R$ is positive semidefinite if and only if $M - N R^{-1} N^{\mathsf T} \succeq 0$.
2. Let $X$ be symmetric with a positive semidefinite block matrix $\begin{bmatrix} A^{\mathsf T} X + X A + Q & X B \\ B^{\mathsf T} X & R \end{bmatrix}$. Show that $X \preceq P$.
3. Conclude that $P$ solves the semidefinite program: maximize $\operatorname{tr} X$ over these $X$.
:::

::: exercise exr:lqrg-convex-gains {level=3}
Let $(A, b)$ be controllable with one input.

1. For $n = 2$, show that the set of the gains $K$ with $A + bK$ Hurwitz is convex. Hint: @thm:stbz-ackermann makes the coefficients of the characteristic polynomial affine functions of $K$.
2. For $n = 3$, use the polynomials $s^3 + s^2 + s + 0.99$ and $s^3 + 3 s^2 + 3 s + 8.9$ to show that the set need not be convex.
:::

::: exercise exr:lqrg-lean-square {level=2 lean=true}
In Lean with Mathlib, prove the completion of the square for one state: if $r \ne 0$ and $2ap - p^2 b^2 / r + q = 0$, then $q x^2 + r u^2 + 2 p x (a x + b u) = r (u + b p x / r)^2$ for all real $x$ and $u$. This is the identity behind @eq:lqrg-square-are for $n = 1$. Use `field_simp`, `ring` and `linear_combination`.
:::

## Talk about it

- The price weighs the place against the force with one number $\rho$. How would you choose $\rho$ for a real cart, and what would you measure first?
- The optimal law for an infinite horizon forgives any gain factor above $\frac12$. Which errors of a real system are not of this kind?
- Gradient descent finds the gain without a model, but each step needs runs of the system. When is it better to identify $A$ and $B$ first and then solve the Riccati equation?
