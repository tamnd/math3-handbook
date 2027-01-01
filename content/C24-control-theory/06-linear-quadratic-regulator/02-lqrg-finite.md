---
title: A finite horizon
---

Start with one state. Let $x' = u$ on $[0, T]$ with the price $\int_0^T (x^2 + u^2) \, dt$. Suppose that the best price from the state $\xi$ at the time $t$ has the form $p(t) \xi^2$. Along any control, $\tfrac{d}{dt} (p x^2) = p' x^2 + 2 p x u$, and
$$ \frac{d}{dt} \bigl( p x^2 \bigr) + x^2 + u^2 = (u + p x)^2 + (p' + 1 - p^2) x^2 . $$
If $p' = p^2 - 1$ and $p(T) = 0$, the last term vanishes. Then the price of each control equals $p(0) x(0)^2$ plus the integral of $(u + px)^2$, and the best control is $u = -p x$. The equation has the solution $p(t) = \tanh(T - t)$. The best price from $x^0$ is $(x^0)^2 \tanh T$, and it tends to $(x^0)^2$ as $T \to \infty$. This section carries out the same steps for matrices.

## The Riccati equation

Let $T > 0$. Let $A, Q \colon [0, T] \to \mathbb{R}^{n \times n}$, $B \colon [0, T] \to \mathbb{R}^{n \times m}$ and $R \colon [0, T] \to \mathbb{R}^{m \times m}$ be continuous, with $Q(t)$ symmetric and $R(t) \succ 0$ for each $t$, and let $S \in \mathbb{R}^{n \times n}$ be symmetric. The state obeys
$$ x' = A(t) x + B(t) u , \qquad x(0) = x^0 , $$ {#eq:lqrg-system}
on $[0, T]$. The controls are all $u \in L^2([0, T], \mathbb{R}^m)$. This class is larger than the admissible controls of @def:fbck-admissible, which are bounded. For each such $u$ the function $B u$ is integrable on $[0, T]$, so @prop:fbck-linear gives exactly one absolutely continuous solution $x$. Its price is
$$ J_T(x^0, u) = \int_0^T \bigl( x^{\mathsf T} Q x + u^{\mathsf T} R u \bigr) \, dt + x(T)^{\mathsf T} S x(T) . $$ {#eq:lqrg-finite-cost}

::: definition def:lqrg-riccati (Matrix Riccati equation) {lean="none: Mathlib has no matrix differential equations of this kind"}
The **matrix Riccati equation** of the data $A, B, Q, R, S$ on $[0, T]$ is
$$ -P'(t) = A(t)^{\mathsf T} P(t) + P(t) A(t) - P(t) B(t) R(t)^{-1} B(t)^{\mathsf T} P(t) + Q(t) , \qquad P(T) = S . $$ {#eq:lqrg-riccati}
A solution on an interval $I \subseteq [0, T]$ that contains $T$ is a $C^1$ function $P \colon I \to \mathbb{R}^{n \times n}$ that satisfies @eq:lqrg-riccati at each point of $I$.
:::

The equation is quadratic in $P$, like the scalar equation of Riccati that N4 treats. A quadratic equation can blow up in finite time. The next theorem says that with $Q \succeq 0$ and $S \succeq 0$ it does not.

::: theorem thm:lqrg-finite (The finite horizon) {lean="none: Mathlib has no control systems"}
Let the data be as above, and assume also $Q(t) \succeq 0$ for all $t$ and $S \succeq 0$.

1. The equation @eq:lqrg-riccati has exactly one solution $P$ on $[0, T]$. Each $P(t)$ is symmetric, and $P(t) \succeq 0$.
2. For each $x^0 \in \mathbb{R}^n$ and each $u \in L^2([0, T], \mathbb{R}^m)$ we have $J_T(x^0, u) \ge (x^0)^{\mathsf T} P(0) x^0$.
3. Equality holds if and only if $u(t) = -R(t)^{-1} B(t)^{\mathsf T} P(t) x(t)$ for almost all $t$. Exactly one control has this property up to a set of measure zero: the control given by the feedback law $u = -R^{-1} B^{\mathsf T} P x$. So the least price is $(x^0)^{\mathsf T} P(0) x^0$, and the optimal control is unique.
:::

::: proof
Step 1: a local solution. Extend $A, B, Q, R$ to continuous functions on $\mathbb{R}$, constant on $(-\infty, 0]$ and on $[T, \infty)$. Then $R(t) \succ 0$ for all $t$, and $t \mapsto R(t)^{-1}$ is continuous. The right side $f(t, P) = -(A^{\mathsf T} P + P A - P B R^{-1} B^{\mathsf T} P + Q)$ is continuous on $\mathbb{R} \times \mathbb{R}^{n \times n}$, and its derivative in $P$ is continuous in $(t, P)$, so $f$ is locally Lipschitz in $P$ by @prop:exu-c1-lipschitz. By @thm:exu-maximal there is exactly one maximal solution with $P(T) = S$, on an open interval $(\omega_-, \omega_+)$ that contains $T$. The transpose $P^{\mathsf T}$ solves the same equation with the same value at $T$, because $S$, $Q$ and $B R^{-1} B^{\mathsf T}$ are symmetric. So $P^{\mathsf T} = P$.

Step 2: the square. Let $s \in [0, T]$ with $s > \omega_-$, let $\xi \in \mathbb{R}^n$, let $u \in L^2([s, T], \mathbb{R}^m)$, and let $x$ solve @eq:lqrg-system on $[s, T]$ with $x(s) = \xi$. The function $x^{\mathsf T} P x$ is absolutely continuous, since $x$ is absolutely continuous and $P$ is $C^1$ on the compact interval $[s, T]$. For almost all $t$
$$ \frac{d}{dt} \bigl( x^{\mathsf T} P x \bigr) = x^{\mathsf T} P' x + 2 x^{\mathsf T} P (A x + B u) = -x^{\mathsf T} Q x + x^{\mathsf T} P B R^{-1} B^{\mathsf T} P x + 2 u^{\mathsf T} B^{\mathsf T} P x , $$
where we used @eq:lqrg-riccati. With $R^{1/2}$ the positive square root of $R$ (@thm:spec-square-root), $|R^{1/2} (u + R^{-1} B^{\mathsf T} P x)|^2 = u^{\mathsf T} R u + 2 u^{\mathsf T} B^{\mathsf T} P x + x^{\mathsf T} P B R^{-1} B^{\mathsf T} P x$. So
$$ \frac{d}{dt} \bigl( x^{\mathsf T} P x \bigr) + x^{\mathsf T} Q x + u^{\mathsf T} R u = \bigl| R^{1/2} \bigl( u + R^{-1} B^{\mathsf T} P x \bigr) \bigr|^2 . $$ {#eq:lqrg-square}
All terms are integrable, since $x$ is continuous and $u$ is square integrable. We integrate from $s$ to $T$ and use $P(T) = S$:
$$ \int_s^T \bigl( x^{\mathsf T} Q x + u^{\mathsf T} R u \bigr) \, dt + x(T)^{\mathsf T} S x(T) = \xi^{\mathsf T} P(s) \xi + \int_s^T \bigl| R^{1/2} \bigl( u + R^{-1} B^{\mathsf T} P x \bigr) \bigr|^2 \, dt . $$ {#eq:lqrg-cost-identity}

Step 3: bounds. The law $u = -R^{-1} B^{\mathsf T} P x$ gives a linear equation with continuous coefficients on $[s, T]$, and its solution gives a continuous control. For it the last integral in @eq:lqrg-cost-identity vanishes, so $\xi^{\mathsf T} P(s) \xi$ equals a price, which is at least $0$ because $Q \succeq 0$, $R \succ 0$ and $S \succeq 0$. For $u = 0$ the solution is $x(t) = \Phi(t, s) \xi$ with the principal matrix solution $\Phi$ of $x' = A(t) x$, and @eq:lqrg-cost-identity gives
$$ \xi^{\mathsf T} P(s) \xi \le \int_s^T \xi^{\mathsf T} \Phi(t, s)^{\mathsf T} Q(t) \Phi(t, s) \xi \, dt + \xi^{\mathsf T} \Phi(T, s)^{\mathsf T} S \, \Phi(T, s) \xi \le c \, |\xi|^2 , $$
where $c$ does not depend on $s$, because $\Phi$, $Q$ and $S$ are bounded on $[0, T]^2$. So $0 \preceq P(s) \preceq c I$ and $\|P(s)\| \le c$ for all $s \in [0, T]$ with $s > \omega_-$.

Step 4: no blow-up. Suppose $\omega_- \ge 0$. The set $\mathcal{K} = [0, T] \times \{ P : \|P\| \le c \}$ is compact. By @thm:exu-blowup, $(t, P(t)) \notin \mathcal{K}$ for all $t > \omega_-$ near $\omega_-$. But such $t$ lie in $[0, T]$, and $\|P(t)\| \le c$ by step 3. This is a contradiction, so $\omega_- < 0$ and $P$ is defined on $[0, T]$. Each solution on $[0, T]$ is a restriction of the maximal solution, so it is unique. This proves part 1.

Step 5: the optimal control. Take $s = 0$ and $\xi = x^0$ in @eq:lqrg-cost-identity. The last integral is at least $0$, which gives part 2, and it vanishes if and only if $u = -R^{-1} B^{\mathsf T} P x$ almost everywhere, which gives the first claim of part 3. Let $u$ be such a control and $x$ its solution. Then $x$ is absolutely continuous and $x' = (A - B R^{-1} B^{\mathsf T} P) x$ almost everywhere, with $x(0) = x^0$. By the uniqueness in @prop:fbck-linear, $x$ is the solution of this linear equation, so $u$ equals the control of the feedback law almost everywhere.
:::

The proof never solves the problem for the control. It shows that the price of every control equals $(x^0)^{\mathsf T} P(0) x^0$ plus a square, and the square vanishes for one control only. This is why the best control is a feedback law, and why it is linear: the price to go is a quadratic form.

::: example ex:lqrg-scalar-horizon (One state, a finite horizon)
Let $x' = ax + bu$ with constants $a$, $b \ne 0$, $q \ge 0$, $r > 0$ and $S = 0$. Then @eq:lqrg-riccati reads $-p' = 2ap - (b^2 / r) p^2 + q$. For $a = 0$ and $b = q = r = 1$ it is $p' = p^2 - 1$, and $p(t) = \tanh(T - t)$, as in the opening of this section. The optimal law is $u = -\tanh(T - t) \, x$. Near the end the gain goes to $0$: a push at the last moment has no time to pay off.
:::

For the double integrator with $\rho = 1$ and a long horizon, @fig:lqrg-riccati shows the entries of $P(t)$. Far from the end they are nearly constant. The constant values are those of @ex:lqrg-two-laws: $\sqrt2$, $1$ and $\sqrt2$. @sec:lqrg-infinite proves this limit.

::: figure fig:lqrg-riccati {fig=c24-lqrg-riccati width=0.8}
The entries $p_{11}$, $p_{12}$ and $p_{22}$ of the solution $P(t)$ of @eq:lqrg-riccati for the double integrator with $Q = \operatorname{diag}(1, 0)$, $R = 1$, $S = 0$ and $T = 10$. Backward from $t = 10$ the entries rise from $0$ and settle at $\sqrt2$, $1$ and $\sqrt2$ in about five units of time.
:::

## A price that rewards distance

Without $Q \succeq 0$ the theorem fails. Let $x' = u$ with the price $\int_0^T (u^2 - x^2) \, dt$ and $S = 0$, so $Q = -1$. The equation reads $p' = p^2 + 1$ with $p(T) = 0$, and its solution is $p(t) = -\tan(T - t)$. It blows up as $T - t$ tends to $\pi/2$. For $T > \pi/2$ no least price exists. Put $\omega = \pi / (2T) < 1$ and $x(t) = c \sin (\omega t)$, which starts at $x(0) = 0$. Since $\omega T = \pi/2$,
$$ \int_0^T \bigl( x'^2 - x^2 \bigr) \, dt = c^2 \omega^2 \frac{T}{2} - c^2 \frac{T}{2} = c^2 \, \frac{T}{2} \, (\omega^2 - 1) , $$
and this tends to $-\infty$ as $c \to \infty$. The blow-up of $P$ is the sign that the price has no minimum.

::: check chk:lqrg-finite
1. Check that $p(t) = \tanh(T - t)$ solves $p' = p^2 - 1$ with $p(T) = 0$.
2. For constant data, why is $P(t)$ symmetric even if we do not assume it?
3. In the example with $Q = -1$ and $T < \pi/2$, is the price of each control at least $0$ from $x(0) = 0$?
:::
