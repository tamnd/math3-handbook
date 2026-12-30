---
title: Exercises
---

::: exercise exr:fbck-spring {level=1}
A mass $m > 0$ on a spring of stiffness $k > 0$ with a damper of constant $c \ge 0$ obeys $m y'' + c y' + k y = F$, where the force $F$ is the control. Write it as $x' = A x + B u$, $y = C x + D u$ with $x = (y, y')$.
:::

::: exercise exr:fbck-time-constant {level=1}
A tank obeys $x' = (u - x) / \tau$ with $\tau = 4$ s, and the control $u = 1$ acts from $x(0) = 0$.

1. Find $x(t)$ and the time at which $x$ reaches $0.95$.
2. The true tank obeys $x' = (0.9 u - x) / \tau$. Which limit does the same control give?
:::

::: exercise exr:fbck-gain {level=1}
Let $x' = 2 x + u$ with the law $u = -\kappa x$. For which $\kappa$ does each solution go to $0$? Find $\kappa$ such that $x$ decays like $e^{-10 t}$. Does this $\kappa$ still work if the true system is $x' = 2 x + 0.9 u$?
:::

::: exercise exr:fbck-sample-scalar {level=1}
Sample $x' = a x + u$ with the step $h > 0$. Find $A_d$ and $B_d$ for $a \ne 0$ and for $a = 0$, and show that the first $B_d$ tends to the second as $a \to 0$.
:::

::: exercise exr:fbck-three-polys {level=1}
Which of $s^2 + 3 s + 2$, $s^3 + s^2 + s + 1$ and $s^3 + 4 s^2 + 5 s + 2$ are Hurwitz polynomials? Use the minors, and then check with the roots.
:::

::: exercise exr:fbck-pendulum {level=2}
A pendulum obeys $\theta'' = -(g / \ell) \sin \theta - c \theta' + u$ with $c \ge 0$. Linearize it at the rest points $(\theta, \theta') = (0, 0)$ and $(\pi, 0)$ with $u = 0$. Show that the second linearization has an eigenvalue with a positive real part for each $c \ge 0$.
:::

::: exercise exr:fbck-same-endpoint {level=2}
Let $x' = x + u$ on $[0, T]$ with $x(0) = 0$ and $U = \mathbb{R}$. Show that for each admissible control $u$ there are infinitely many admissible controls with the same endpoint $x(T)$.
:::

::: exercise exr:fbck-nowhere-c1 {level=2}
Let $q_1, q_2, \dots$ list the rational numbers of $(0, 1)$. Put $u(t) = \sum_{j : q_j < t} 2^{-j}$ for $t \in [0, 1]$, and let $x$ solve $x' = u$ with $x(0) = 0$. Show that $u$ is an admissible control with values in $[0, 1]$, and that $x$ is a solution that has no derivative at any rational point of $(0, 1)$.
:::

::: exercise exr:fbck-actuator {level=2}
A motor reacts with a lag: $x' = a x + b v + d$ and $T v' = -v + u$, with $b \ne 0$, $T > 0$ and a constant $d$. Use the law $u = -\kappa x - \kappa_I z$ with $z(t) = \int_0^t x$.

1. Show that $T x''' + (1 - a T) x'' + (b \kappa - a) x' + b \kappa_I x = 0$.
2. Show that $x(t) \to 0$ for all $x(0)$, $v(0)$ and $d$ if and only if $a T < 1$, $b \kappa > a$, $b \kappa_I > 0$ and $(1 - a T)(b \kappa - a) > T b \kappa_I$.
3. For $a = b = 1$, $T = 0.1$ and $\kappa = 3$, find the range of $\kappa_I$. What happens at its upper end?
:::

::: exercise exr:fbck-positive-coeffs {level=2}
Show that $s^4 + s^3 + s^2 + s + 1$ has positive coefficients and two roots with a positive real part. Which minor of Hurwitz fails?
:::

::: exercise exr:fbck-pendulum-sampled {level=2 compute=true}
Take the pendulum of @exr:fbck-pendulum at the bottom with $g / \ell = 9.81$ and $c = 0$. Compute $A_d$ and $B_d$ for $h = 0.1$ to four decimals, and check that $\det A_d = 1$.
:::

::: exercise exr:fbck-affine {level=2}
Let $f(x, u) = g(x) + G(x) u$, where $g : X \to \mathbb{R}^n$ and $G : X \to \mathbb{R}^{n \times m}$ are $C^1$.

1. Show that $f$ is $C^1$ on $X \times \mathbb{R}^m$, and find $A(s)$ and $B(s)$ of @thm:fbck-variational.
2. For $x' = -x + x u$ with $x(0) = \xi$, find $E_T(\xi, u)$ in closed form, and check @eq:fbck-endpoint-derivative at $(\xi, u) = (1, 0)$.
:::

::: exercise exr:fbck-quadratic-bounded {level=3}
Let $x' = x^2 + u$ with $|u| \le 1$. Show that a start $x^0$ has a control whose solution exists and is bounded on $[0, \infty)$ if and only if $x^0 \le 1$.
:::

::: exercise exr:fbck-hurwitz-four {level=3}
Let $p = a_0 s^4 + a_1 s^3 + a_2 s^2 + a_3 s + a_4$ with $a_0 > 0$. Use @thm:fbck-routh and the test for $n = 3$ to show that $p$ is Hurwitz if and only if $a_1 > 0$, $a_1 a_2 - a_0 a_3 > 0$, $a_3 (a_1 a_2 - a_0 a_3) - a_1^2 a_4 > 0$ and $a_4 > 0$. Compare with the minors $\Delta_1$ to $\Delta_4$.
:::

::: exercise exr:fbck-weak {level=3}
Say that admissible controls $u_k$ on $[0, T]$ converge weakly to an admissible $u$ if $|u_k| \le r$ for all $k$, $|u| \le r$, and $\int_a^b u_k \to \int_a^b u$ for each $[a, b] \subseteq [0, T]$.

1. Let $u_k(t) = 1$ where $\sin(2 \pi k t) \ge 0$ and $u_k(t) = -1$ elsewhere. Show that $u_k \to 0$ weakly.
2. For $x' = u^2$ with $x(0) = 0$, show that the endpoints $x_k(T)$ do not converge to the endpoint for $u = 0$.
3. Let $f(x, u) = g(x) + G(x) u$ on $X = \mathbb{R}^n$, with $g$ and $G$ of class $C^1$ and Lipschitz with the constant $L$. Show that $u_k \to u$ weakly gives $x_k \to x$ uniformly on $[0, T]$ for the same start. So the failure in part 2 needs an $f$ that is not affine in $u$.
:::

::: exercise exr:fbck-lipschitz-bound {level=3}
Let $|f(y, v) - f(z, v)| \le L |y - z|$ for all $y, z \in X$ and $v \in U$. Let $x$ and $y$ be solutions on $[t_0, t_1]$ for the same admissible control. Show that $|x(t) - y(t)| \le e^{L (t - t_0)} |x(t_0) - y(t_0)|$. Show that the bound is sharp for $x' = L x + u$, and that it can be far from sharp for $x' = -L x + u$.
:::

::: exercise exr:fbck-lean-quadratic {level=2 lean=true}
In Lean with Mathlib, prove that for real $b$ and $c$, all complex roots of $s^2 + b s + c$ have a negative real part if and only if $b > 0$ and $c > 0$. Use `Complex.ext`, `Real.sq_sqrt` and `linear_combination`.
:::

## Talk about it

- A child holds a broom and cannot write down its equation. What does the child measure, and which part of @sec:fbck-feedback does the hand carry out?
- Integral control removes a constant disturbance without measuring it. Which disturbances can it not remove, and what would a law need to know to remove them?
- @prop:fbck-delay limits the gain by the delay. Find a feedback loop in daily life where a delay makes people overshoot, and estimate $a$ and $\tau$.
