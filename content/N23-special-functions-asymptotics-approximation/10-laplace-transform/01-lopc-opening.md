---
title: From a table to a theorem
---

## Reading a table backwards

N4 solves an equation such as $y' + 2y = 2$ with $y(0) = 0$ in three moves. The [[laplace-transform]] turns the equation into $(s + 2) Y(s) = \frac2s$. Algebra gives $Y(s) = \frac1s - \frac{1}{s + 2}$. Then a table has $\frac1s$ next to the function 1 and $\frac{1}{s + 2}$ next to $e^{-2t}$, and so $y(t) = 1 - e^{-2t}$.

The last move reads the table from right to left. This is allowed only if no other function has the same transform. If we change $y$ at the point $t = 3$, no integral of $y$ changes, so the transform stays the same. So two different functions can have one transform. Can they also differ on an interval, or on a set of positive measure? And if a transform is not in the table, how do we find its function?

This chapter answers both questions. It works with the largest class of functions for which the integral makes sense near each finite point.

::: definition def:lopc-transform (Transform of a locally integrable function) {lean="none: Mathlib has the Mellin transform as mellin and no Laplace transform as a limit over [0, T]"}
A function $f \colon [0, \infty) \to \mathbb{C}$ is *locally integrable* if it is measurable and $\int_0^T |f(t)| \, dt < \infty$ for each $T > 0$. Let $f$ be locally integrable, and let $s \in \mathbb{C}$. If the limit
$$ F(s) = \mathcal{L}f(s) = \lim_{T \to \infty} \int_0^T e^{-st} f(t) \, dt $$ {#eq:lopc-transform}
exists in $\mathbb{C}$, we say that the transform *converges* at $s$. If $\int_0^\infty e^{-t \operatorname{Re} s} |f(t)| \, dt < \infty$, it *converges absolutely* at $s$.
:::

Absolute convergence implies convergence. N4 asks for a piecewise continuous $f$ with $|f(t)| \le M e^{\alpha t}$ and for real $s > \alpha$ (@def:lsys-laplace). Then the transform converges absolutely, and both definitions give the same number. Functions such as $t^{-1/2}$ or $\ln t$ are new, because they are not bounded near 0. We write $\int_0^\infty e^{-st} f(t) \, dt$ for the limit in @eq:lopc-transform, also where the convergence is not absolute.

## One point of convergence gives a half-plane

A power series that converges at one point converges in a disc. A Laplace integral has a half-plane in place of the disc. The reason is the same: we sum by parts, or here, we integrate by parts.

Let the transform converge at $s_0$, and let
$$ \rho(t) = \int_t^\infty e^{-s_0 u} f(u) \, du . $$ {#eq:lopc-rest}
This function is continuous, it tends to 0 as $t \to \infty$, and $\rho' = -e^{-s_0 t} f(t)$ almost everywhere. For $w = s - s_0$ and $0 \le T < T'$ we get
$$ \int_T^{T'} e^{-st} f(t) \, dt = e^{-wT} \rho(T) - e^{-wT'} \rho(T') - w \int_T^{T'} e^{-wt} \rho(t) \, dt . $$ {#eq:lopc-parts}
Integration by parts is allowed here, because $\rho$ and $e^{-wt}$ are absolutely continuous on $[T, T']$, and so is their product (@thm:ldiff-ftc for the real and the imaginary part). The formula has only values of $\rho$, which are small. The function $f$ itself is gone.

For $0 < \delta < \frac\pi2$ let $S_\delta$ be the closed sector that consists of $s_0$ and of all $s \ne s_0$ with $|\operatorname{Arg}(s - s_0)| \le \frac\pi2 - \delta$. @fig:lopc-half-plane shows it.

::: figure fig:lopc-half-plane {fig=n23-lopc-half-plane width=0.75}
The plane of $s$ for a function with the abscissa of convergence $\sigma_c = 0$ and the abscissa of absolute convergence $\sigma_a = 1$, as in @ex:lopc-abscissa. The transform converges in the light and in the dark half-plane, and absolutely in the dark one. From a point $s_0$ of convergence the sector $S_\delta$ opens to the right. Its two sides make the angle $\delta$ with the vertical line through $s_0$.
:::

::: theorem thm:lopc-abscissa (The half-plane of convergence) {lean="none: Mathlib has no Laplace transform that converges only conditionally"}
Let $f$ be locally integrable on $[0, \infty)$, and let its transform converge at $s_0 \in \mathbb{C}$.

1. The transform converges at each $s$ with $\operatorname{Re} s > \operatorname{Re} s_0$. For each $\delta \in (0, \frac\pi2)$ the convergence is uniform in $S_\delta$, and $F$ is continuous on $S_\delta$.
2. $F$ is holomorphic in the half-plane $\operatorname{Re} s > \operatorname{Re} s_0$, and there
$$ F^{(n)}(s) = \int_0^\infty (-t)^n e^{-st} f(t) \, dt \qquad (n = 0, 1, 2, \dots) , $$ {#eq:lopc-derivative}
where the integral is a limit as in @eq:lopc-transform.
:::

::: proof
*Uniform convergence.* Let $r_T = \sup_{t \ge T} |\rho(t)|$. Then $r_T \to 0$ as $T \to \infty$. For $s \in S_\delta$ with $w = s - s_0 \ne 0$ we have $\operatorname{Re} w \ge |w| \sin \delta > 0$. The last integral in @eq:lopc-parts is at most $r_T / \operatorname{Re} w$ in modulus. So
$$ \Big| \int_T^{T'} e^{-st} f(t) \, dt \Big| \le 2 r_T + \frac{|w|}{\operatorname{Re} w} \, r_T \le \Big( 2 + \frac{1}{\sin \delta} \Big) r_T . $$ {#eq:lopc-uniform}
For $w = 0$ the bound holds too. The right side does not depend on $s$ or $T'$ and tends to 0. By Cauchy's criterion the integrals over $[0, T]$ converge uniformly in $S_\delta$. Each point with $\operatorname{Re} s > \operatorname{Re} s_0$ lies in some $S_\delta$.

*The integrals over $[0, T]$.* Let $F_T(s) = \int_0^T e^{-st} f(t) \, dt$. The series $e^{-st} = \sum_k \frac{(-t)^k}{k!} s^k$ converges uniformly for $0 \le t \le T$, so $F_T(s) = \sum_k \frac{s^k}{k!} \int_0^T (-t)^k f(t) \, dt$ for each $s$. Hence $F_T$ is an entire function. We differentiate the power series $n$ times and use the exponential series again: $F_T^{(n)}(s) = \int_0^T (-t)^n e^{-st} f(t) \, dt$. In particular $F_T$ is continuous, and so is its uniform limit $F$ on $S_\delta$.

*The limit.* A compact subset of the half-plane $\operatorname{Re} s > \operatorname{Re} s_0$ lies in some $S_\delta$. So $F_T \to F$ locally uniformly as $T \to \infty$. By the theorem of Weierstrass (@thm:cif-weierstrass) $F$ is holomorphic and $F_T^{(n)}(s) \to F^{(n)}(s)$ for each $n$. This is @eq:lopc-derivative.
:::

With $T = 0$ and $T' \to \infty$, @eq:lopc-parts becomes a formula for $F$ with an integral that converges absolutely. We write it with
$$ \Phi(t) = \int_0^t e^{-s_0 u} f(u) \, du = \rho(0) - \rho(t) . $$ {#eq:lopc-phi}
Since $w \int_0^\infty e^{-wt} \rho(0) \, dt = \rho(0)$,
$$ F(s) = (s - s_0) \int_0^\infty e^{-(s - s_0) t} \, \Phi(t) \, dt \qquad (\operatorname{Re} s > \operatorname{Re} s_0) . $$ {#eq:lopc-by-parts}
The function $\Phi$ is continuous and bounded. So we can often replace a transform that converges badly by the transform of a bounded continuous function.

::: remark rem:lopc-bounded (Bounded integrals are enough)
Suppose only that $\Phi$ in @eq:lopc-phi is bounded, for some $s_0$ at which the transform need not converge. Integration by parts with $\Phi$ in place of $-\rho$ gives $\int_0^T e^{-st} f(t) \, dt = e^{-wT} \Phi(T) + w \int_0^T e^{-wt} \Phi(t) \, dt$. For $\operatorname{Re} w > 0$ this converges as $T \to \infty$. So the transform converges for $\operatorname{Re} s > \operatorname{Re} s_0$, and @eq:lopc-by-parts holds.
:::

## Two abscissas

Let $\sigma_c$ be the infimum of all $\operatorname{Re} s$ for which the transform converges at $s$, with $\sigma_c = \infty$ if there is no such $s$. By the theorem the transform converges for $\operatorname{Re} s > \sigma_c$ and diverges for $\operatorname{Re} s < \sigma_c$. The number $\sigma_c \in [-\infty, \infty]$ is the **abscissa of convergence of a Laplace transform**. On the line $\operatorname{Re} s = \sigma_c$ everything can happen, as on the circle of convergence of a power series.

Absolute convergence depends only on $\operatorname{Re} s$, and it passes from $s_0$ to all $s$ with $\operatorname{Re} s \ge \operatorname{Re} s_0$. The *abscissa of absolute convergence* $\sigma_a$ is the infimum of the real parts of these $s$. So $\sigma_c \le \sigma_a$. For a power series the two numbers would be equal. For a Laplace integral they can differ.

::: example ex:lopc-abscissa (Two half-planes)
Let $f(t) = e^t \cos(e^t)$. This function oscillates faster and faster while it grows. We claim that $\sigma_c = 0$ and $\sigma_a = 1$.

The substitution $u = e^t$ gives
$$ \int_0^T e^{-st} f(t) \, dt = \int_1^{e^T} u^{-s} \cos u \, du . $$ {#eq:lopc-example-u}

*Absolute convergence.* Let $\sigma = \operatorname{Re} s$. The integral $\int_1^\infty u^{-\sigma} |\cos u| \, du$ is finite for $\sigma > 1$. For $\sigma = 1$ we use $|\cos u| \ge \cos^2 u = \frac12 (1 + \cos 2u)$. The integral of $\frac{1}{2u}$ over $[1, \infty)$ is infinite, and $\int_1^U \frac{\cos 2u}{u} \, du$ stays bounded. So the integral is infinite for $\sigma = 1$, and $\sigma_a = 1$.

*Convergence.* We integrate by parts:
$$ \int_1^U u^{-s} \cos u \, du = U^{-s} \sin U - \sin 1 + s \int_1^U u^{-s-1} \sin u \, du . $$ {#eq:lopc-example-parts}
For $\sigma > 0$ the first term tends to 0, and the integral on the right converges absolutely. So the transform converges for $\sigma > 0$. Now let $s = iy$. A second integration by parts shows that the integral on the right still converges as $U \to \infty$. But $U^{-iy} \sin U$ has no limit: it is 0 for $U = k\pi$, and its modulus is 1 for $U = (k + \frac12) \pi$. So the transform diverges at each point of the line $\operatorname{Re} s = 0$, and $\sigma_c = 0$.

Yet $F$ has no singularity on this line. The right side of @eq:lopc-example-parts with $U = \infty$ is $F(s) = -\sin 1 + s \int_1^\infty u^{-s-1} \sin u \, du$. By @eq:lopc-example-u, with $\sin u$ in place of $\cos u$, this integral is a transform, and it converges for $\sigma > -1$. So $F$ has a holomorphic continuation to $\operatorname{Re} s > -1$, and after more steps to all of $\mathbb{C}$. For example, $F(1) = \int_1^\infty \frac{\cos u}{u} \, du = -0.337404$ to six digits.
:::

::: pitfall pit:lopc-no-singularity (The line of convergence need not have a singular point)
On the circle of convergence of a power series there is always a singular point of the sum. For a Laplace integral this is false, as @ex:lopc-abscissa shows. So we cannot read $\sigma_c$ from the formula of $F$. The largest real part of a singular point is only a lower bound for $\sigma_c$.
:::

::: check chk:lopc-opening
1. Find $\sigma_c$ and $\sigma_a$ for $f(t) = e^{3t}$, for $f(t) = e^{-t^2}$ and for $f(t) = e^{t^2}$.
2. The transform of $f$ converges at $s_0 = 2 + 5i$. At which of the points $3$, $2$, $1 + 5i$ must it converge?
3. The transform of $f(t) = \frac{\sin t}{t}$ converges at 0 but not absolutely. What is @eq:lopc-by-parts for $s_0 = 0$ in this case, and what does it say about $F(s)$ as $s \to 0+$?
:::
