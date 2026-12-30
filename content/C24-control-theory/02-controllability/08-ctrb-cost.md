---
title: What a short time costs
---

By @thm:ctrb-energy, the least energy that steers $x^0$ to $x^1$ in the time $T$ is $d^{\mathsf T} W_T^{-1} d$ with $d = x^1 - e^{AT} x^0$. As $T$ goes to $0$, the matrix $W_T$ goes to $0$, and its inverse grows. This section finds how fast it grows, and what happens when $T$ grows without bound.

## The double integrator

In @ex:ctrb-double-integrator we found $W_T$ and $\det W_T = T^4/12$ for $x_1' = x_2$, $x_2' = u$. So
$$ W_T^{-1} = \begin{bmatrix} 12/T^3 & -6/T^2 \\ -6/T^2 & 4/T \end{bmatrix} . $$
A move over the distance $1$ from rest to rest has $x^0 = 0$ and $x^1 = d = (1, 0)$, and it costs $12/T^3$. In half the time it costs $8$ times as much. To reach the speed $1$ from rest and be back at the start place at the time $T$, with $d = (0, 1)$, costs only $4/T$. The position is expensive, since the control reaches it through two integrations, and the speed through one.

The eigenvalues of $W_T$ show the same exponent. The larger eigenvalue $\lambda_{\max}$ is at least $e_2^{\mathsf T} W_T e_2 = T$ and at most the trace $T + T^3/3 \le 4T/3$, for $0 < T \le 1$. The smaller one is $\lambda_{\min} = \det W_T / \lambda_{\max}$, so
$$ \frac{T^3}{16} \le \lambda_{\min}(W_T) \le \frac{T^3}{12} \qquad (0 < T \le 1) . $$

## The exponent of the short time

For a symmetric matrix $W$ we have $\lambda_{\min}(W) = \min_{|w| = 1} w^{\mathsf T} W w$. By @thm:ctrb-energy with $x^0 = 0$, the largest least energy of a target $x^1$ with $|x^1| = 1$ is the largest eigenvalue of $W_T^{-1}$, which is $1/\lambda_{\min}(W_T)$. So the next result says how the price of the worst unit move grows as $T$ goes to $0$.

::: proposition prop:ctrb-short-time (The exponent of the short time) {lean="none: no Lean tie is planned"}
Let $(A, B)$ be controllable, and let $k$ be the least number with $\operatorname{rank} [B, AB, \dots, A^k B] = n$. There are constants $0 < c_1 \le c_2$ with
$$ c_1 T^{2k+1} \le \lambda_{\min}(W_T) \le c_2 T^{2k+1} \qquad \text{for all } 0 < T \le 1 . $$
:::

By @thm:ctrb-kalman the matrix $\mathcal{C}(A, B)$ has rank $n$, so $k \le n - 1$. Each power of $A$ in $A^j B$ stands for one integration between the control and the state.

::: proof
Put $a = \lVert A \rVert$ and $b = \lVert B \rVert$, with the operator norms. For a unit vector $w$ let $f_w(s) = B^{\mathsf T} e^{A^{\mathsf T} s} w \in \mathbb{R}^m$. By @eq:ctrb-gramian-form, $w^{\mathsf T} W_T w = \int_0^T |f_w(s)|^2 \, ds$. The series of the exponential gives
$$ f_w(s) = \sum_{j \ge 0} \frac{s^j}{j!} v_j , \qquad v_j = B^{\mathsf T} (A^{\mathsf T})^j w , \qquad |v_j| \le a^j b . $$
For $0 \le s \le 1$ and each $q \ge 0$, the bound $(q + i)! \ge q! \, i!$ gives
$$ \Big| \sum_{j \ge q} \frac{s^j}{j!} v_j \Big| \le s^q a^q b \sum_{i \ge 0} \frac{a^i}{(q + i)!} \le \frac{a^q b e^a}{q!} \, s^q . $$ {#eq:ctrb-tail}

The upper bound. The matrix $[B, \dots, A^{k-1} B]$ has rank less than $n$, so there is a unit vector $w$ with $w^{\mathsf T} A^j B = 0$ for $j < k$. For $k = 0$ each unit $w$ will do. Then $v_j = 0$ for $j < k$, and @eq:ctrb-tail with $q = k$ gives $|f_w(s)| \le a^k b e^a s^k / k!$. So
$$ \lambda_{\min}(W_T) \le \int_0^T |f_w|^2 \, ds \le \Big( \frac{a^k b e^a}{k!} \Big)^2 \frac{T^{2k+1}}{2k+1} . $$

The lower bound near $0$. Let $M = [B, AB, \dots, A^k B]$. The vector $M^{\mathsf T} w$ stacks $v_0, \dots, v_k$. Since $M$ has rank $n$, the map $w \mapsto M^{\mathsf T} w$ is one to one. So the continuous function $|M^{\mathsf T} w|$ has a positive minimum $\sigma$ on the unit sphere, which is compact. Let $H$ be the $(k+1) \times (k+1)$ matrix with the entries $H_{ij} = \int_0^1 \tau^{i+j} \, d\tau / (i! \, j!)$ for $0 \le i, j \le k$. For $c \in \mathbb{R}^{k+1}$, the number $c^{\mathsf T} H c = \int_0^1 \big( \sum_j c_j \tau^j / j! \big)^2 d\tau$ is positive unless $c = 0$, since a nonzero polynomial has only finitely many roots. So $H$ is positive definite. Let $\gamma > 0$ be its least eigenvalue. Applied to each of the $m$ coordinates, this gives for vectors $c_0, \dots, c_k \in \mathbb{R}^m$
$$ \int_0^1 \Big| \sum_{j=0}^k \frac{\tau^j}{j!} c_j \Big|^2 d\tau \ge \gamma \sum_{j=0}^k |c_j|^2 . $$

Split $f_w = p_w + r_w$, where $p_w$ is the sum over $j \le k$. Substitute $s = T\tau$ and use the last inequality with $c_j = T^j v_j$. Since $T^{2j} \ge T^{2k}$ for $T \le 1$,
$$ \int_0^T |p_w|^2 \, ds = T \int_0^1 \Big| \sum_{j=0}^k \frac{\tau^j}{j!} T^j v_j \Big|^2 d\tau \ge \gamma T^{2k+1} \sum_{j=0}^k |v_j|^2 = \gamma T^{2k+1} |M^{\mathsf T} w|^2 \ge \gamma \sigma^2 T^{2k+1} . $$
By @eq:ctrb-tail with $q = k + 1$ we have $|r_w(s)| \le \rho s^{k+1}$ with $\rho = a^{k+1} b e^a / (k+1)!$. The triangle inequality in $L^2(0, T; \mathbb{R}^m)$ gives
$$ \Big( \int_0^T |f_w|^2 \Big)^{1/2} \ge \sqrt{\gamma} \, \sigma \, T^{k + 1/2} - \frac{\rho \, T^{k + 3/2}}{\sqrt{2k + 3}} . $$
Let $T_0 = 1$ if $\rho = 0$, and else $T_0 = \min \big( 1, \sqrt{\gamma} \, \sigma \sqrt{2k+3} / (2\rho) \big)$. For $0 < T \le T_0$ the right side is at least $\sqrt{\gamma} \, \sigma \, T^{k+1/2} / 2$. This holds for each unit $w$, so $\lambda_{\min}(W_T) \ge \gamma \sigma^2 T^{2k+1} / 4$.

The lower bound on $[T_0, 1]$. For $T_0 \le T \le 1$ the matrix $W_T - W_{T_0} = \int_{T_0}^T e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds$ is positive semidefinite. So $\lambda_{\min}(W_T) \ge \lambda_{\min}(W_{T_0}) \ge \gamma \sigma^2 T_0^{2k+1} / 4 \ge (\gamma \sigma^2 T_0^{2k+1} / 4) \, T^{2k+1}$.

So $c_1 = \gamma \sigma^2 T_0^{2k+1} / 4$ serves on all of $(0, 1]$. Let $c_2$ be the constant of the upper bound. At $T = 1$ both bounds hold, so $c_1 \le \lambda_{\min}(W_1) \le c_2$.
:::

For the double integrator, $\operatorname{rank} B = 1$ and $\operatorname{rank} [B, AB] = 2$, so $k = 1$ and the exponent is $3$, as we computed. For three integrators in a row the exponent is $5$. The rate $T^{-(2k+1)}$ holds only for the worst direction. In the double integrator the speed with the position back at the start costs only $4/T$.

## The Gramian over an infinite time

When each eigenvalue of $A$ has a negative real part, the integrand of $W_T$ decays, and $W_T$ has a limit as $T \to \infty$. Chapter 1 calls such a matrix a Hurwitz matrix.

::: proposition prop:ctrb-infinite-gramian (The Gramian over an infinite time) {lean="none: no Lean tie is planned"}
Let each eigenvalue of $A$ have a negative real part. Then the integral
$$ W_\infty = \int_0^\infty e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds $$
converges, and $W_\infty$ is the only $n \times n$ matrix $W$ with
$$ A W + W A^{\mathsf T} + B B^{\mathsf T} = 0 . $$ {#eq:ctrb-lyapunov}
Its kernel is $(\operatorname{im} \mathcal{C}(A, B))^\perp$. So $W_\infty$ is positive definite if and only if $(A, B)$ is controllable.
:::

::: proof
Decay. By @thm:jor-existence, $A = P J P^{-1}$ with a complex invertible $P$ and a Jordan matrix $J$. Each entry of $e^{Js}$ is $0$ or $s^j e^{\lambda s} / j!$ for an eigenvalue $\lambda$ of $A$ and some $j < n$. Let $2\alpha > 0$ be the least of the numbers $-\operatorname{Re} \lambda$. Then $|s^j e^{\lambda s}| \le s^j e^{-\alpha s} e^{-\alpha s}$, and $s^j e^{-\alpha s}$ is bounded on $[0, \infty)$. So there is a $K$ with $\lVert e^{As} \rVert \le K e^{-\alpha s}$ for $s \ge 0$. The integrand has norm at most $K^2 \lVert B \rVert^2 e^{-2\alpha s}$, so the integral converges, and $W_T \to W_\infty$ as $T \to \infty$.

The equation. By @prop:lsys-exp-derivative, $\frac{d}{ds} e^{As} = A e^{As} = e^{As} A$. So
$$ \frac{d}{ds} \big( e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \big) = A e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} + e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} A^{\mathsf T} . $$
Integrate over $[0, T]$: $e^{AT} B B^{\mathsf T} e^{A^{\mathsf T} T} - B B^{\mathsf T} = A W_T + W_T A^{\mathsf T}$. As $T \to \infty$, the first term goes to $0$, and the limit is @eq:ctrb-lyapunov for $W = W_\infty$.

Uniqueness. Apply @cor:tp-sylvester to the matrices $A$ and $A^{\mathsf T}$ in place of its $A$ and $B$. The matrix $A^{\mathsf T}$ has the same eigenvalues as $A$. For two eigenvalues $\lambda$ and $\mu$ we have $\operatorname{Re}(\lambda + \mu) < 0$, so $\lambda + \mu \ne 0$. So the equation $AX + XA^{\mathsf T} = -B B^{\mathsf T}$ has exactly one complex solution, and $W_\infty$ is this solution.

The kernel. The matrix $W_\infty$ is symmetric and positive semidefinite, so $W_\infty w = 0$ if and only if $w^{\mathsf T} W_\infty w = 0$. The number $w^{\mathsf T} W_T w$ does not decrease as $T$ grows, and it tends to $w^{\mathsf T} W_\infty w$. So $w^{\mathsf T} W_\infty w = 0$ if and only if $w^{\mathsf T} W_T w = 0$ for all $T > 0$. By @thm:ctrb-image each $\ker W_T$ is $(\operatorname{im} W_T)^\perp = (\operatorname{im} \mathcal{C}(A, B))^\perp$. So $\ker W_\infty = (\operatorname{im} \mathcal{C}(A, B))^\perp$, and the last claim follows from @thm:ctrb-kalman.
:::

The Lyapunov equation @thm:lyap-equation of N4 has the form $A^{\mathsf T} P + PA = -Q$ with a positive definite $Q$. With $A^{\mathsf T}$ in place of $A$, @eq:ctrb-lyapunov has this form with $Q = B B^{\mathsf T}$. But $B B^{\mathsf T}$ has rank at most $m$, so it is only positive semidefinite when $m < n$, and that theorem does not apply. The proposition replaces it: controllability takes the place of a positive definite $Q$.

The limit has a meaning for the cost. Let $(A, B)$ be controllable, and let $x^1 \ne 0$. A control that steers $0$ to $x^1$ in the time $T$ also does it in a time $T' > T$. First let $u = 0$ for the time $T' - T$, so that the state stays at $0$. So the least energy $(x^1)^{\mathsf T} W_T^{-1} x^1$ does not grow with $T$. Since $W_T \to W_\infty$ and $W_\infty$ is invertible, it tends to $(x^1)^{\mathsf T} W_\infty^{-1} x^1 > 0$. No waiting brings the price below this number.

## A satellite with one thruster

::: example ex:ctrb-satellite (A satellite with one thruster)
A satellite moves on a circular orbit with the angular speed $\omega$. Chapter 3 uses the same equations for the small deviations, in coordinates that turn with the orbit. With the unit of time $1/\omega$ they are $r'' = 3r + 2s'$ and $s'' = -2r' + u$. Here $r$ is the error of the radius, $s$ is the error of the angle along the orbit, and $u$ is a push along the orbit. One orbit takes the time $2\pi$. With the state $x = (r, r', s, s')$,
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 3 & 0 & 0 & 2 \\ 0 & 0 & 0 & 1 \\ 0 & -2 & 0 & 0 \end{bmatrix} , \qquad b = e_4 . $$
Then $Ab = (0, 2, 1, 0)$, $A^2 b = (2, 0, 0, -4)$ and $A^3 b = (0, -2, -4, 0)$. The determinant of $\mathcal{C}(A, b)$ is $-12$, and the first three columns have rank $3$. So the pair is controllable, with $k = 3$ in @prop:ctrb-short-time.

A push along the radius, with $b = e_2$, gives a pair that is not controllable. Here $w = (2, 0, 0, 1)$ satisfies $w^{\mathsf T} A = 0$ and $w^{\mathsf T} e_2 = 0$, so $2r + s'$ never changes, whatever the control does. Indeed, $(2r + s')' = 2r' + (-2r') = 0$. The rank of $\mathcal{C}(A, e_2)$ is $3$.

Take the tangential push, and move the satellite along its orbit by the angle $1$: from rest to $x^1 = (0, 0, 1, 0)$. The least energy $(x^1)^{\mathsf T} W_T^{-1} x^1$, computed with Simpson's rule on our test machine, is about $1.0953 \times 10^4$ for $T = 1$, $80.02$ for $T = 2$ and $0.01960$ for $T = 6$. For short times the price grows like $T^{-7}$: from $T = 0.25$ to $T = 0.125$ it grows by the factor $128.1$, near $2^7 = 128$.

A long time is cheap here. A small push changes the radius of the orbit, and an orbit with another radius has another speed. With $u = 0$, the solution $r = c$, $s = -3ct/2$ shows this drift. The angle then moves by itself, and the thruster only starts and stops the drift. @fig:ctrb-energy compares the satellite with the double integrator.
:::

::: figure fig:ctrb-energy {fig=c24-ctrb-energy width=0.6}
The least energy against the time $T$, on logarithmic scales. The line is $12/T^3$, the move of the double integrator over the distance $1$ from rest to rest, with the slope $-3$. The curve is the satellite of @ex:ctrb-satellite moved along its orbit by the angle $1$, with the dots at $T = 1$, $2$ and $6$. Its slope near $T = 0.5$ is close to $-7$.
:::

::: check chk:ctrb-cost
1. For the double integrator, what does a move over the distance $1$ from rest to rest cost in the time $2$? What does it cost in the time $2$ to reach the speed $1$ from rest and be back at the start place?
2. Let $m = n$ and let $B$ be invertible. What is $k$ in @prop:ctrb-short-time, and how does $\lambda_{\min}(W_T)$ behave for small $T$?
3. Solve @eq:ctrb-lyapunov for $A = \operatorname{diag}(-1, -2)$ and $B = (1, 1)^{\mathsf T}$. Is the solution positive definite?
:::
