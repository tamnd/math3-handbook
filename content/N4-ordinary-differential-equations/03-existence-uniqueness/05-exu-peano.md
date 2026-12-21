---
title: When uniqueness fails
---

The Lipschitz condition gave existence and uniqueness together. The two parts need different things. Peano's theorem of N3 gives a solution for each continuous right side, and this section shows that continuity does not give uniqueness. Then it proves Osgood's theorem, which gives uniqueness under a condition weaker than Lipschitz's.

## Existence without a Lipschitz condition

In N3, Peano's theorem gave a solution of $y' = f(t, y)$, $y(a) = y_0$ on $[a, a + h]$ for each continuous $f$ on a rectangle, with $h = \min(\alpha, r/M)$ as in the theorem of Picard and Lindelöf (@thm:asc-peano). The proof took a limit of Euler polygons by the theorem of Arzelà and Ascoli. It works without change for systems on a box $[a, a + \alpha] \times \bar B(\mathbf{x}_0, r)$. The polygons have the speed at most $M$, they form a bounded and equicontinuous family of maps into $\mathbb{R}^n$, and a subsequence converges uniformly to a solution. The reflection of @thm:exu-picard-lindelof gives the left side. So a continuous $\mathbf{f}$ on an open set $U$ has a solution through each point of $U$.

The theorem does not say which polygons converge, only that some subsequence does. When there are several solutions, different subsequences can pick different ones.

## Many solutions

::: example ex:exu-cube-root (The equation $y' = 3y^{2/3}$)
The right side $f(t, y) = 3y^{2/3} = 3 (y^2)^{1/3}$ is continuous on $\mathbb{R}^2$, and it is locally Lipschitz on each of the half planes $y > 0$ and $y < 0$, by @prop:exu-c1-lipschitz. It is not locally Lipschitz near $y = 0$. Through the point $(0, 0)$ pass the solutions $y = 0$ and $y = t^3$. For each $a \le 0 \le b$ the function
$$ y(t) = \begin{cases} (t - a)^3 & t < a , \\ 0 & a \le t \le b , \\ (t - b)^3 & t > b \end{cases} $$
is a solution on $\mathbb{R}$ as well: on each of the three pieces it solves the equation, and at $a$ and $b$ the pieces meet with the value $0$ and the derivative $0$. The cases $a = -\infty$ and $b = \infty$, with a missing piece, give still more solutions. So there are infinitely many solutions through $(0, 0)$, each of them on all of $\mathbb{R}$.
:::

@fig:exu-nonunique shows the solutions through $(0, 0)$. They fill the region between the axis $y = 0$ and the cubic $y = t^3$: each point of this region lies on one of them. A point $(t_1, y_1)$ with $y_1 \ne 0$ has a unique solution near $t_1$, by @thm:exu-picard-lindelof on a half plane. Uniqueness fails only where the solutions touch the line $y = 0$, and there they can wait any time before they leave it.

::: figure fig:exu-nonunique {fig=n4-exu-nonunique width=0.75}
Solutions of $y' = 3y^{2/3}$ through $(0, 0)$. Each one stays on the axis $y = 0$ for a while, on an interval $[a, b]$ with $a \le 0 \le b$, and leaves it along a shifted cubic $(t - b)^3$ to the right and $(t - a)^3$ to the left. The accent curve is $y = t^3$, with $a = b = 0$. Each point of the shaded region between the axis and the cubic lies on a solution through the origin.
:::

::: pitfall pit:exu-numerics-nonunique (A program picks one solution)
Euler's method for $y' = 3y^{2/3}$ from $y(0) = 0$ gives $y_k = 0$ for all $k$, since $f(t, 0) = 0$. So does each method of Runge and Kutta. The program returns one solution and gives no sign that others exist. A rounding error of $10^{-16}$ in the initial value gives the solution $(t + 10^{-16/3})^3$, which leaves the axis at once. A program can not decide a question of uniqueness. Only the analysis of $f$ can.
:::

## Osgood's condition

The Lipschitz condition bounds $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert$ by a linear function of the distance. For $y' = 3y^{2/3}$ the bound near $0$ is $3|y - z|^{2/3}$, which is much larger than linear for small distances. Osgood found the exact line between the two cases: it is a property of the integral of $1/\omega$ near $0$.

::: definition def:exu-osgood-condition (Osgood's condition)
Let $\omega \colon [0, \infty) \to [0, \infty)$ be continuous and increasing, with $\omega(0) = 0$, $\omega(r) > 0$ for $r > 0$, and
$$ \int_0^{1} \frac{dr}{\omega(r)} = \infty . $$ {#eq:exu-osgood-integral}
The map $\mathbf{f} \colon U \to \mathbb{R}^n$ satisfies the **Osgood condition** with the modulus $\omega$ if
$$ \lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le \omega(\lVert \mathbf{x} - \mathbf{y} \rVert) \qquad \text{for all } (t, \mathbf{x}), (t, \mathbf{y}) \in U . $$
:::

::: lean def:exu-osgood-condition
:::

The Lipschitz condition is the case $\omega(r) = Lr$, where the integral is $\int_0^1 dr/(Lr) = \infty$. The modulus $\omega(r) = r \log(1/r)$ for $0 < r \le e^{-1}$, continued by the constant $e^{-1}$ for $r > e^{-1}$, also satisfies @eq:exu-osgood-integral, since $\int_\varepsilon^{1/e} dr/(r \log(1/r)) = \log \log(1/\varepsilon)$. The modulus $\omega(r) = 3r^{2/3}$ of the example does not: $\int_0^1 dr/(3r^{2/3}) = 1$. @fig:exu-osgood compares the three integrals.

::: figure fig:exu-osgood {fig=n4-exu-osgood width=0.75}
The integral $G(\varepsilon) = \int_\varepsilon^{1/e} dr/\omega(r)$ against $\log_{10}(1/\varepsilon)$ for three moduli. For $\omega(r) = r$ it grows linearly. For $\omega(r) = r \log(1/r)$ it grows like $\log \log (1/\varepsilon)$, slowly but without bound: the accent curve. For $\omega(r) = 3r^{2/3}$ it stays below $e^{-1/3} \approx 0.72$ (dashed). The first two moduli give uniqueness, and the third does not.
:::

::: theorem thm:exu-osgood (Osgood's uniqueness theorem)
Let $\mathbf{f}$ be continuous on $U$ and satisfy the Osgood condition with a modulus $\omega$. Let $\mathbf{x}$ and $\mathbf{y}$ be solutions of @eq:exu-system on an interval $J$, with $\mathbf{x}(t_0) = \mathbf{y}(t_0)$ for one $t_0 \in J$. Then $\mathbf{x} = \mathbf{y}$ on $J$.
:::

::: proof
Let $u(t) = \lVert \mathbf{x}(t) - \mathbf{y}(t) \rVert$. We show $u = 0$ for $t > t_0$; the reflection $t \mapsto 2t_0 - t$ gives the other side, since the reflected field satisfies the same condition. Suppose that $u(t_1) > 0$ for some $t_1 > t_0$ in $J$. The integral equations give, for $t_0 \le t \le t_1$,
$$ u(t) \le \int_{t_0}^t \omega(u(s)) \, ds . $$
For $\varepsilon > 0$ let $U_\varepsilon(t) = \varepsilon + \int_{t_0}^t \omega(u(s)) \, ds$. Then $U_\varepsilon$ is of class $C^1$ with $U_\varepsilon \ge \varepsilon > 0$, and $u < U_\varepsilon$. Since $\omega$ is increasing, $U_\varepsilon' = \omega(u) \le \omega(U_\varepsilon)$.

Let $G(r) = \int_r^1 ds/\omega(s)$ for $r > 0$. It is a decreasing $C^1$ function with $G' = -1/\omega$, and $G(r) \to \infty$ as $r \to 0$ by @eq:exu-osgood-integral. By the chain rule,
$$ \frac{d}{dt} G(U_\varepsilon(t)) = -\frac{U_\varepsilon'(t)}{\omega(U_\varepsilon(t))} \ge -1 , $$
so $G(U_\varepsilon(t_1)) \ge G(\varepsilon) - (t_1 - t_0)$. Now $U_\varepsilon(t_1) > u(t_1)$ and $G$ is decreasing, so $G(u(t_1)) \ge G(U_\varepsilon(t_1)) \ge G(\varepsilon) - (t_1 - t_0)$. Let $\varepsilon \to 0$: the right side tends to $\infty$, but the left side is a fixed number. This is a contradiction, so $u = 0$.
:::

The proof is the proof of Grönwall's inequality with $\omega$ in place of the linear function $Lu$. For the Lipschitz case $\omega(r) = Lr$ the function $G$ is $-\log(r)/L$, and the inequality $G(U_\varepsilon(t_1)) \ge G(\varepsilon) - (t_1 - t_0)$ says $U_\varepsilon(t_1) \le \varepsilon e^{L(t_1 - t_0)}$, which is Grönwall's bound with $C = \varepsilon$.

The function $f(y) = -y \log|y|$, with $f(0) = 0$, satisfies no Lipschitz condition near $0$, since $f'(y) = -\log|y| - 1$ is unbounded. On a strip $|y| < \delta$ with a small $\delta$ it satisfies the Osgood condition with the modulus $3r\log(1/r)$. So the theorem gives uniqueness for $y' = -y\log|y|$, and @exr:exu-log-lipschitz proves the bound and finds the solutions.

::: check chk:exu-peano
1. Find two solutions of $y' = \sqrt{|y|}$ with $y(0) = 0$.
2. Does $\omega(r) = r^2$ satisfy @eq:exu-osgood-integral? Which functions $\mathbf{f}$ satisfy the Osgood condition with this modulus?
3. Why do Euler's method and the true solutions of $y' = 3y^{2/3}$, $y(0) = 1$ not show the problem of @pit:exu-numerics-nonunique?
:::
