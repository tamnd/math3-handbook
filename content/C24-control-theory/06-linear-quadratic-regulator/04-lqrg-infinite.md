---
title: An infinite horizon
---

In the opening of @sec:lqrg-finite the best price for $x' = u$ on $[0, T]$ was $(x^0)^2 \tanh T$, with the law $u = -\tanh(T - t) \, x$. As $T \to \infty$ the price tends to $(x^0)^2$ and the gain tends to $-1$. Is the law $u = -x$ the best law for the price $\int_0^\infty (x^2 + u^2) \, dt$ with no end? Along $u = -x$ we get $x = x^0 e^{-t}$ and the price $2 \int_0^\infty (x^0)^2 e^{-2t} \, dt = (x^0)^2$. This section shows that the limit of the finite problems solves the problem with no end.

## The problem and the algebraic equation

From now on the data are constant: $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n \times m}$, a symmetric $Q \succeq 0$ and a symmetric $R \succ 0$. We write $G = B R^{-1} B^{\mathsf T}$, which is symmetric and positive semidefinite. The controls are all $u \in L^2_{\mathrm{loc}}([0, \infty), \mathbb{R}^m)$, that is, all measurable $u$ that are square integrable on each bounded interval. For such $u$, @prop:fbck-linear on each $[0, T]$ gives exactly one solution $x$ of $x' = Ax + Bu$, $x(0) = x^0$, on $[0, \infty)$. Its price is
$$ J(x^0, u) = \int_0^\infty \bigl( x^{\mathsf T} Q x + u^{\mathsf T} R u \bigr) \, dt \in [0, \infty] . $$ {#eq:lqrg-infinite-cost}

::: definition def:lqrg-are (Algebraic Riccati equation) {lean="none: Mathlib has no control systems"}
The **algebraic Riccati equation** of the data $A, B, Q, R$ is the equation
$$ \operatorname{Ric}(X) = A^{\mathsf T} X + X A - X G X + Q = 0 $$ {#eq:lqrg-are}
for a symmetric matrix $X \in \mathbb{R}^{n \times n}$. A solution is a symmetric $X$ with $\operatorname{Ric}(X) = 0$.
:::

A constant solution of @eq:lqrg-riccati with $S = X$ is exactly a solution of @eq:lqrg-are. For constant data, @eq:lqrg-riccati reads $-P' = \operatorname{Ric}(P)$.

## The least price

::: theorem thm:lqrg-infinite (The infinite horizon) {lean="none: Mathlib has no control systems"}
Let the data be constant as above, and let $(A, B)$ be stabilizable. For $T > 0$ let $P_T$ be the solution of @eq:lqrg-riccati on $[0, T]$ with $S = 0$, and put $\Pi(T) = P_T(0)$ and $\Pi(0) = 0$.

1. The matrix $\Pi(T)$ is nondecreasing in $T$, and it converges as $T \to \infty$ to a symmetric matrix $P \succeq 0$ that solves @eq:lqrg-are.
2. For each $x^0 \in \mathbb{R}^n$ and each control $u \in L^2_{\mathrm{loc}}([0, \infty), \mathbb{R}^m)$ we have $J(x^0, u) \ge (x^0)^{\mathsf T} P x^0$. The feedback law $u = K x$ with $K = -R^{-1} B^{\mathsf T} P$ gives the price $(x^0)^{\mathsf T} P x^0$, and each control with this price equals the control of the law almost everywhere.
3. Each solution $\tilde P \succeq 0$ of @eq:lqrg-are satisfies $P \preceq \tilde P$. So $P$ is the least positive semidefinite solution.
:::

The plan of the proof has four points.

- Constant data make the finite problems shifts of each other, so $P_T(t) = \Pi(T - t)$.
- A longer horizon costs more, and a stabilizing law $K_0$ bounds all prices, so $\Pi(T)$ increases to a limit $P$.
- If $\operatorname{Ric}(P) \ne 0$, then the derivative of $\Pi$ has a limit that is not $0$, and $\Pi$ cannot converge.
- The finite prices bound $J$ from below, the square of @eq:lqrg-square with $P' = 0$ bounds the price of $u = Kx$ from above, and a parallelogram identity gives uniqueness.

::: proof
Step 1: time invariance. Let $0 < T' < T$. The function $t \mapsto P_T(t + T - T')$ on $[0, T']$ solves @eq:lqrg-riccati, because the data do not depend on $t$, and its value at $T'$ is $P_T(T) = 0$. By the uniqueness in @thm:lqrg-finite it equals $P_{T'}$. At $t = 0$ this gives $P_T(T - T') = \Pi(T')$. So $P_T(t) = \Pi(T - t)$ for $0 \le t < T$, and at $t = T$ both sides vanish. Hence $\Pi$ is $C^1$ on $(0, \infty)$ and $\Pi'(\tau) = \operatorname{Ric}(\Pi(\tau))$.

Step 2: monotone. Let $T' < T$, let $x^0 \in \mathbb{R}^n$, and let $u$ be the optimal control on $[0, T]$ from @thm:lqrg-finite. Since $Q \succeq 0$ and $R \succ 0$, the integrand of @eq:lqrg-finite-cost is at least $0$. So
$$ (x^0)^{\mathsf T} \Pi(T) x^0 = J_T(x^0, u) \ge J_{T'}(x^0, u|_{[0, T']}) \ge (x^0)^{\mathsf T} \Pi(T') x^0 . $$
So $\Pi(T') \preceq \Pi(T)$.

Step 3: a bound. By @def:stbz-stabilizable there is $K_0$ such that $F_0 = A + B K_0$ is Hurwitz. The law $u = K_0 x$ gives $x(t) = e^{F_0 t} x^0$, and by @lem:lqrg-lyapunov its price is $(x^0)^{\mathsf T} X_0 x^0$, where $X_0$ solves $F_0^{\mathsf T} X_0 + X_0 F_0 = -(Q + K_0^{\mathsf T} R K_0)$. The price on $[0, T]$ is at most the price on $[0, \infty)$, so $\Pi(T) \preceq X_0$ for all $T$.

Step 4: the limit. For each $\xi$ the function $T \mapsto \xi^{\mathsf T} \Pi(T) \xi$ is nondecreasing and bounded by $\xi^{\mathsf T} X_0 \xi$, so it converges. For a symmetric $M$ we have $2 \xi^{\mathsf T} M \eta = (\xi + \eta)^{\mathsf T} M (\xi + \eta) - \xi^{\mathsf T} M \xi - \eta^{\mathsf T} M \eta$. With $\xi = e_i$ and $\eta = e_j$ this shows that each entry of $\Pi(T)$ converges. Let $P$ be the limit. It is symmetric, and $0 \preceq P \preceq X_0$.

Step 5: the algebraic equation. Put $M = \operatorname{Ric}(P)$. Since $\operatorname{Ric}$ is continuous, $\Pi'(\tau) \to M$ as $\tau \to \infty$. Suppose $M \ne 0$. A nonzero symmetric matrix has a nonzero eigenvalue, so there is $\xi$ with $c = \xi^{\mathsf T} M \xi \ne 0$. For $\tau \ge \tau_0$ the number $\xi^{\mathsf T} \Pi'(\tau) \xi$ has the sign of $c$ and absolute value at least $|c| / 2$. Then $|\xi^{\mathsf T} \Pi(\tau) \xi - \xi^{\mathsf T} \Pi(\tau_0) \xi| \ge |c| (\tau - \tau_0) / 2$, which tends to $\infty$. This is against step 4. So $\operatorname{Ric}(P) = 0$. This proves part 1.

Step 6: the lower bound. Let $u$ be a control and $T > 0$. The integrand is at least $0$, so $J(x^0, u) \ge J_T(x^0, u|_{[0, T]}) \ge (x^0)^{\mathsf T} \Pi(T) x^0$ by @thm:lqrg-finite. Let $T \to \infty$.

Step 7: the law attains the bound. Repeat the computation of @eq:lqrg-square with the constant $P$. Since $\operatorname{Ric}(P) = 0$, for each control and almost all $t$
$$ \frac{d}{dt} \bigl( x^{\mathsf T} P x \bigr) + x^{\mathsf T} Q x + u^{\mathsf T} R u = \bigl| R^{1/2} \bigl( u + R^{-1} B^{\mathsf T} P x \bigr) \bigr|^2 . $$ {#eq:lqrg-square-are}
For $u = Kx$ the right side vanishes, so $\int_0^T (x^{\mathsf T} Q x + u^{\mathsf T} R u) \, dt = (x^0)^{\mathsf T} P x^0 - x(T)^{\mathsf T} P x(T) \le (x^0)^{\mathsf T} P x^0$, because $P \succeq 0$. Let $T \to \infty$. With step 6 the price of the law is $(x^0)^{\mathsf T} P x^0$.

Step 8: uniqueness. For pairs $w = (x, u)$ of functions on $[0, \infty)$ put $q(w) = \int_0^\infty (x^{\mathsf T} Q x + u^{\mathsf T} R u) \, dt \in [0, \infty]$. Let $u_1$ and $u_2$ both have the price $c = (x^0)^{\mathsf T} P x^0$, with solutions $x_1$ and $x_2$, and put $w_i = (x_i, u_i)$. The integrand is a positive semidefinite quadratic form of $(x, u)$, so at each $t$ the parallelogram identity holds, and after integration
$$ q\bigl( \tfrac12 (w_1 + w_2) \bigr) + q\bigl( \tfrac12 (w_1 - w_2) \bigr) = \tfrac12 q(w_1) + \tfrac12 q(w_2) = c . $$
The pair $\frac12 (w_1 + w_2)$ is the control $\frac12 (u_1 + u_2)$ with its solution from $x^0$, so its price is at least $c$ by step 6. Hence $q(\frac12 (w_1 - w_2)) = 0$, so $\int_0^\infty (u_1 - u_2)^{\mathsf T} R (u_1 - u_2) \, dt = 0$, and $u_1 = u_2$ almost everywhere. The control of the law is one of them, by step 7. This proves part 2.

Step 9: the least solution. Let $\tilde P \succeq 0$ solve @eq:lqrg-are. The constant function $\tilde P$ solves @eq:lqrg-riccati with $S = \tilde P$. By @thm:lqrg-finite, $(x^0)^{\mathsf T} \tilde P x^0$ is the least price on $[0, T]$ with the end price $x(T)^{\mathsf T} \tilde P x(T)$. For each control this price is at least the price with $S = 0$, which is at least $(x^0)^{\mathsf T} \Pi(T) x^0$. So $\Pi(T) \preceq \tilde P$ for all $T$, and $P \preceq \tilde P$. This proves part 3.
:::

Step 1 also says how the finite problem looks from far away. For fixed $t$ and $T \to \infty$, $P_T(t) = \Pi(T - t) \to P$. So the optimal law of a long finite horizon is close to $u = Kx$ until the end comes near. @fig:lqrg-riccati shows this for the double integrator.

::: example ex:lqrg-scalar-infinite (One state)
Let $x' = ax + bu$ with $b \ne 0$, $q > 0$ and $r > 0$. Then @eq:lqrg-are reads $2ap - (b^2 / r) p^2 + q = 0$. The product of its two roots is $-qr/b^2 < 0$, so exactly one root is positive:
$$ p = \frac{a r + \sqrt{a^2 r^2 + q r b^2}}{b^2} , \qquad a - \frac{b^2}{r} p = -\sqrt{a^2 + \frac{q b^2}{r}} . $$
The closed loop is stable for each $a$, also for an unstable plant with $a > 0$. For $a = b = r = 1$ and $q = 3$ we get $p = 3$, the law $u = -3x$ and the closed loop $x' = -2x$.
:::

::: example ex:lqrg-double-are (The double integrator)
Let $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $Q = \operatorname{diag}(1, 0)$ and $R = \rho > 0$. The pair $(A, B)$ is controllable, so it is stabilizable. For $X = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ we get $A^{\mathsf T} X + X A = \begin{bmatrix} 0 & a \\ a & 2b \end{bmatrix}$ and $X G X = \rho^{-1} \begin{bmatrix} b^2 & bc \\ bc & c^2 \end{bmatrix}$. So @eq:lqrg-are is the system
$$ 1 - b^2 / \rho = 0 , \qquad a - bc / \rho = 0 , \qquad 2b - c^2 / \rho = 0 . $$
The third equation needs $b \ge 0$, so $b = \sqrt\rho$ and $c = \pm \sqrt2 \, \rho^{3/4}$. With the minus sign, $a = bc/\rho < 0$, and $X$ is not positive semidefinite. So the only positive semidefinite solution is
$$ P = \begin{bmatrix} \sqrt2 \, \rho^{1/4} & \rho^{1/2} \\ \rho^{1/2} & \sqrt2 \, \rho^{3/4} \end{bmatrix} , \qquad K = -\rho^{-1} B^{\mathsf T} P = \begin{bmatrix} -\rho^{-1/2} & -\sqrt2 \, \rho^{-1/4} \end{bmatrix} . $$
For $\rho = 1$ this is the law $u = -x - \sqrt2 \, x'$ of @ex:lqrg-two-laws, now proved optimal among all controls. For $\rho = 0.01$ it is $u = -10 x - 4.472 x'$. The closed loop has the characteristic polynomial $s^2 + \sqrt2 \, \rho^{-1/4} s + \rho^{-1/2}$.
:::

## When the regulator does not stabilize

@thm:lqrg-infinite says nothing about stability. The law is optimal, but the price may not see the state. Let $x' = x + u$ with $Q = 0$ and $R = 1$. Then @eq:lqrg-are reads $2p - p^2 = 0$, with the solutions $p = 0$ and $p = 2$. The least one is $p = 0$, so the optimal control is $u = 0$ with the price $0$, and the state $x^0 e^t$ grows without bound. The other solution gives $u = -2x$, the state $x^0 e^{-t}$ and the price $\int_0^\infty 4 (x^0)^2 e^{-2t} \, dt = 2 (x^0)^2$. It stabilizes, but it is not optimal. The unstable motion $e^t$ is free, because $Q$ does not see it. The next theorem says that this is the only way to fail.

For $Q \succeq 0$ we say that $(Q, A)$ is detectable or observable if the pair with the output matrix $Q$ has this property. Since $Q z = 0$ if and only if $Q^{1/2} z = 0$, the pairs $(Q, A)$ and $(Q^{1/2}, A)$ have the same unobservable motions, so they are detectable or observable together. The same holds for $(C, A)$ for each $C$ with $Q = C^{\mathsf T} C$, since $z^* Q z = |C z|^2$ for $z \in \mathbb{C}^n$.

::: theorem thm:lqrg-detectable (Detectability gives stability) {lean="none: Mathlib has no control systems"}
Let the hypotheses of @thm:lqrg-infinite hold, let $P$ and $K$ be as there, and let $(Q, A)$ be detectable.

1. The matrix $A + BK$ is Hurwitz.
2. The matrix $P$ is the only positive semidefinite solution of @eq:lqrg-are.
3. If $(Q, A)$ is observable, then $P \succ 0$.
:::

::: proof
Put $F = A + BK = A - GP$. Since $\operatorname{Ric}(P) = 0$,
$$ F^{\mathsf T} P + P F = A^{\mathsf T} P + P A - 2 P G P = -Q - P G P . $$ {#eq:lqrg-closed-lyapunov}

Part 1. Let $F v = \lambda v$ with $v \in \mathbb{C}^n$, $v \ne 0$, and suppose $\operatorname{Re} \lambda \ge 0$. Multiply @eq:lqrg-closed-lyapunov by $v^*$ on the left and by $v$ on the right:
$$ 2 \operatorname{Re} \lambda \; v^* P v = -v^* Q v - \bigl| R^{-1/2} B^{\mathsf T} P v \bigr|^2 . $$
The left side is at least $0$ and the right side is at most $0$, so both vanish. Then $|Q^{1/2} v|^2 = v^* Q v = 0$ gives $Q v = 0$, and $B^{\mathsf T} P v = 0$ gives $K v = 0$. So $A v = F v - B K v = \lambda v$, and the matrix with the blocks $\lambda I - A$ and $Q$ maps $v$ to $0$. This is against @thm:obsv-detectable (b). So each eigenvalue of $F$ has a negative real part.

Part 2. Let $\tilde P \succeq 0$ solve @eq:lqrg-are, and put $D = \tilde P - P$. By @thm:lqrg-infinite, $D \succeq 0$. Subtract the two equations and use $\tilde P G \tilde P - P G P = D G D + D G P + P G D$:
$$ F^{\mathsf T} D + D F = D G D . $$
The matrix $F$ is Hurwitz by part 1, and $D G D \succeq 0$. By @lem:lqrg-lyapunov with $M = -DGD$, $D = -\int_0^\infty e^{F^{\mathsf T} t} D G D \, e^{F t} \, dt \preceq 0$. So $D = 0$.

Part 3. Let $(x^0)^{\mathsf T} P x^0 = 0$. The law $u = Kx$ then has the price $0$. So $\int_0^\infty u^{\mathsf T} R u \, dt = 0$, which gives $u = 0$ almost everywhere, and the state is $x(t) = e^{At} x^0$. Also $\int_0^\infty |Q^{1/2} e^{At} x^0|^2 \, dt = 0$, and the integrand is continuous, so $Q^{1/2} e^{At} x^0 = 0$ for all $t \ge 0$. By @eq:obsv-kernels and the observability of $(Q^{1/2}, A)$, $x^0 = 0$. So $P \succ 0$.
:::

In the example $x' = x + u$ with $Q = 0$, the pair $(Q, A) = (0, 1)$ is not detectable, and both conclusions fail: the optimal loop is unstable, and the equation has two positive semidefinite solutions. In @ex:lqrg-double-are the pair $(Q, A)$ is observable, since $Q e^{At} z = 0$ for all $t$ forces $z_1 + t z_2 = 0$. So $P \succ 0$ there, and indeed $\det P = 2\rho - \rho = \rho > 0$.

::: check chk:lqrg-infinite
1. For $x' = -x + u$ with $q = 3$ and $r = 1$, find the least solution $p \ge 0$ of @eq:lqrg-are, the gain and the closed loop.
2. In step 3 of the proof of @thm:lqrg-infinite, why is $\Pi(T) \preceq X_0$ for each stabilizing $K_0$, and not only for the best one?
3. Let $A$ be Hurwitz and $Q = 0$. What are $P$ and the optimal control, and is the closed loop stable?
:::
