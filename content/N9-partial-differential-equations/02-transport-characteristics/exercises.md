---
title: Exercises
---

::: exercise exr:pfo-gauss-shift {level=1}
Solve $u_t + 3u_x = 0$ with $u(x, 0) = e^{-x^2}$. Where is the maximum at the time $t = 2$, and how large is it?
:::

::: exercise exr:pfo-growth-line {level=1}
Solve $u_x + 2u_y = u$ on the plane with $u(x, 0) = x$. Check your solution in the equation.
:::

::: exercise exr:pfo-linear-field {level=1}
Find the characteristic curves of $u_t + xu_x = 0$ and sketch them in the $(x, t)$ plane. Solve the equation with $u(x, 0) = g(x)$, $g \in C^1(\mathbb{R})$. What is $\lim_{t \to \infty} u(x, t)$ for fixed $x$?
:::

::: exercise exr:pfo-tanh {level=1}
Let $u_t + uu_x = 0$ with $u(x, 0) = -\tanh x$. Find the breaking time and the place where the solution breaks.
:::

::: exercise exr:pfo-hyperbolas {level=2}
Consider $xu_x - yu_y = 0$ with $u(x, x) = x^2$.

1. Find the characteristics, and solve the problem in the open quadrant $x > 0$, $y > 0$. Show that the solution there is unique.
2. Show that $u = xy$ and $u = xy + \min(xy, 0)^2$ are two $C^1$ solutions on the whole plane. Why is this no contradiction to part 1?
:::

::: exercise exr:pfo-source {level=2}
Complete the proof of @prop:pfo-source: show that the function @eq:pfo-source-solution is of class $C^1$ on $\mathbb{R}^n \times [0, \infty)$ and satisfies @eq:pfo-source.
:::

::: exercise exr:pfo-quasilinear-line {level=2}
Solve $uu_x + u_y = 1$ with $u(x, x) = \frac x2$. At which point of the line $y = x$ are the data characteristic? Find the largest $c$ such that your formula gives a solution for $y < c$.
:::

::: exercise exr:pfo-only-zero {level=2}
Let $u$ be of class $C^1$ on the closed disc $x^2 + y^2 \le 1$ with $xu_x + yu_y = -u$. Show that $u = 0$. Which functions solve the equation in the disc without its center?
:::

::: exercise exr:pfo-square-integral {level=2}
Let $b$ be as in @thm:pfo-transport with $\operatorname{div} b = 0$, and let $u$ be the solution for a $g \in C^1(\mathbb{R}^n)$ with compact support. Show that $\int_{\mathbb{R}^n} u(x, t)^2 \, dx$ does not depend on $t$. For which continuous functions $h$ does your proof work for $\int h(u) \, dx$?
:::

::: exercise exr:pfo-characteristic-data {level=3}
Let $a \in \mathbb{R}^2$ with $a \ne 0$, let $c \in \mathbb{R}$, and let $L = \{x_0 + sa : s \in \mathbb{R}\}$. Let a $C^1$ function $g(s)$ be given. Consider $C^1$ solutions of $a \cdot \nabla u + cu = 0$ on $\mathbb{R}^2$ with $u(x_0 + sa) = g(s)$ for all $s$. Show that there are infinitely many if $g' + cg = 0$, and none otherwise.
:::

::: exercise exr:pfo-cube-root {level=3}
Let $u_t + uu_x = 0$ with $g \in C^3(\mathbb{R})$ bounded, and let $T = -1/\min g'$ be finite and positive. Suppose that $g'(\xi) = -\frac1T$ only at isolated points, that $\xi_0$ is one of them, and that $g'''(\xi_0) > 0$. Let $x^* = \xi_0 + Tg(\xi_0)$.

1. Show that $\Phi_T'(\xi_0) = \Phi_T''(\xi_0) = 0$ and $\Phi_T'''(\xi_0) = Tg'''(\xi_0)$, and that $\Phi_T$ is a bijection of $\mathbb{R}$. So $u(x, T) = g(\Phi_T^{-1}(x))$ is defined.
2. Show that, as $x \to x^*$,
$$ u(x, T) - g(\xi_0) = -\frac1T \Big( \frac{6 (x - x^*)}{T g'''(\xi_0)} \Big)^{1/3} (1 + o(1)) . $$
3. Compute this for $g(x) = \frac{1}{1 + x^2}$, and compute the profile of $g(x) = \sin x$ near $x = \pi$ in the same way.
:::

::: exercise exr:pfo-two-transports {level=3}
Let $c > 0$, and let $u \in C^2(\mathbb{R} \times [0, \infty))$ satisfy $u_{tt} = c^2 u_{xx}$ with $u(x, 0) = g(x)$ and $u_t(x, 0) = h(x)$, where $g \in C^2(\mathbb{R})$ and $h \in C^1(\mathbb{R})$.

1. Show that $v = u_t + cu_x$ satisfies a transport equation, and find $v$.
2. Solve $u_t + cu_x = v$ with @prop:pfo-source, and show that
$$ u(x, t) = \frac{g(x + ct) + g(x - ct)}{2} + \frac{1}{2c} \int_{x - ct}^{x + ct} h(y) \, dy . $$
:::

::: exercise exr:pfo-population {level=3}
Prove parts 3 and 4 of @prop:pfo-population. For part 4, let $v = u - c_1 e^{r_0 t}w_0(a)$, show that $D(t) = v(0, t)$ satisfies $D(t) \ge \int_0^t \beta(a) S(a) D(t - a) \, da$, and estimate $\max(-D, 0)$.
:::

::: exercise exr:pfo-spread {level=3}
Let $0 < \lambda < 1$, and let $U_j^k$ be computed by the upwind scheme from $U_j^0 = 1$ for $j \le 0$ and $U_j^0 = 0$ for $j > 0$. Let $w_m = \binom km \lambda^m (1 - \lambda)^{k-m}$, let $N = k\lambda$ be an integer, and let $\sigma^2 = k\lambda(1 - \lambda)$.

1. Show that $U_j^k = \sum_{m \ge j} w_m$, and that $\sum_m w_m e^{(m - N)s} = \big( \lambda e^{(1 - \lambda)s} + (1 - \lambda)e^{-\lambda s} \big)^k$ for $s \in \mathbb{R}$. Conclude that $\sum_m (m - N)^2 w_m = \sigma^2$ and $\sum_m (m - N)^4 w_m \le 3\sigma^4 + \sigma^2$.
2. Let $u_j = 1$ for $j \le N$ and $u_j = 0$ for $j > N$ be the exact values. Show that $h \sum_j |U_j^k - u_j| = h \sum_m |m - N| w_m$.
3. Show that this error is at most $\sqrt{(1 - \lambda)bt_k h}$, and at least half of this number if $\sigma \ge 1$.
:::

::: exercise exr:pfo-lagrange1779 {level=4 source=lagrange1779}
Lagrange solved the equation $Pu_x + Qu_y = R$, where $P, Q, R$ are functions of class $C^1$ of $(x, y, u)$ with $(P, Q) \ne (0, 0)$, through two integrals. These are functions $\varphi, \psi$ of $(x, y, z)$ of class $C^1$ with
$$ P\varphi_x + Q\varphi_y + R\varphi_z = 0 , \qquad P\psi_x + Q\psi_y + R\psi_z = 0 . $$

1. Let $G \in C^1(\mathbb{R}^2)$ and $W(x, y, z) = G(\varphi, \psi)$. Let $u$ be a $C^1$ function with $W(x, y, u(x, y)) = 0$ and $W_z \ne 0$ at these points. Show that $u$ solves the equation.
2. Let $u$ be a $C^1$ solution. Show that the functions $\varphi(x, y, u(x, y))$ and $\psi(x, y, u(x, y))$ of $(x, y)$ have the Jacobian determinant $0$. So neither varies independently of the other.
3. Solve $xu_x + yu_y = 2xy$ for $x > 0$ with the integrals $\varphi = \frac yx$ and $\psi = z - xy$. Show that you have found all $C^1$ solutions there.
:::

::: exercise exr:pfo-courant1928 {level=4 source=courant1928}
Consider $u_t + bu_x = 0$ with $b > 0$ and schemes of the form
$$ U_j^{k+1} = \alpha U_{j-1}^k + \beta U_j^k + \gamma U_{j+1}^k , \qquad U_j^0 = g(jh) , $$
where $\alpha, \beta, \gamma$ depend only on $\lambda = \frac{b\tau}{h}$, and $\lambda$ is fixed while $h \to 0$.

1. Let $\lambda > 1$. For each such scheme and each $t > 0$, find a $g \in C^\infty(\mathbb{R})$ with compact support and a sequence $h_i \to 0$ such that the computed values at $(0, t)$ do not converge to $u(0, t)$.
2. Let $0 < \lambda \le 1$. Show that the centered scheme has no bound $\sup_j |U_j^k| \le C \sup_j |U_j^0|$ with a number $C$ that does not depend on $k$ and on the data. So the condition $\lambda \le 1$ does not give stability.
3. Let $0 < \lambda \le 1$, and let $g$ be bounded and uniformly continuous. Show that the upwind scheme converges uniformly: $\sup_j |U_j^k - u(jh, t_k)| \to 0$ as $h \to 0$, uniformly for $t_k \le t_{\max}$.
:::

::: exercise exr:pfo-order {level=2 compute=true}
Program the upwind scheme with $b = 1$ on an interval that contains the moving profile. For $\lambda = 0.8$ and $\lambda = 0.5$ and $h = \frac{1}{20}, \frac{1}{40}, \dots, \frac{1}{320}$ compute at $t = 1$ the largest error for $g(x) = e^{-4x^2}$. Compute also $h \sum_j |U_j - u_j|$ for the step $g = 1$ for $x \le 0$, $g = 0$ for $x > 0$. By which factor does each error shrink when $h$ is halved? Compare with @thm:pfo-upwind and @exr:pfo-spread.
:::

::: exercise exr:pfo-lean {level=2 lean=true}
State and prove in Lean with Mathlib: if $g \colon \mathbb{R} \to \mathbb{R}$ is differentiable and $u(x, t) = g(x - bt)$, then $u_t + bu_x = 0$ at every point.
:::

## Talk about it

- Teach a classmate why $g(x - bt)$ moves to the right for $b > 0$, without a formula for $g$. Then let your classmate explain why the solution of $u_t + uu_x = 0$ changes its shape although every value stays constant.
- A traffic report says that the end of a traffic jam moves backward while every car moves forward. Which of the equations of this chapter can describe this? What must be the sign of $a(u)$?
- The centered difference quotient approximates $u_x$ better than the one-sided one, but the scheme built from it fails. How would you explain to an engineer what else is needed besides accuracy?
- Project: write the balance law for cars with density $\rho$ and speed $v(\rho) = 1 - \rho$ on a long road. Choose a smooth initial density that rises to a dense region. Predict the breaking time with @thm:pfo-breaking, draw the characteristics, and compare with a computation by an upwind scheme that chooses its side by the sign of the speed $a(\rho)$.
