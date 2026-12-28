---
title: "The verification theorem"
---

To solve a control problem, guess a function $w$, check that it solves @eq:hjb-hjb, and read off the control from the infimum. The next theorem says that this guess is the value. It assumes only @eq:hjb-lipschitz, so the controls and the costs may be unbounded, as in the regulator and the portfolio problem.

::: theorem thm:hjb-verification (Verification theorem)
Assume @eq:hjb-lipschitz, and let $f$ and $g$ be continuous. Let $w \in C^{1, 2}([0, T) \times \mathbb{R}^n)$ be continuous on $[0, T] \times \mathbb{R}^n$ with $\lvert w(s, y) \rvert \le C (1 + \lvert y \rvert^\ell)$ for some constants $C$ and $\ell$.

1. If $\partial_t w + L^u w + f(\cdot, u) \ge 0$ on $[0, T) \times \mathbb{R}^n$ for every $u \in U$ and $w(T, \cdot) = g$, then $w(t, x) \le J(t, x; u)$ for every admissible control $u$ of finite cost from $(t, x)$. So $w \le v$.
2. If moreover $\alpha^*$ is a Markov control with $\partial_t w(s, y) + L^{\alpha^*(s, y)} w(s, y) + f(y, \alpha^*(s, y)) = 0$ for all $(s, y)$, and the feedback $u^*_s = \alpha^*(s, X^*_s)$ is admissible and of finite cost from $(t, x)$, then $w(t, x) = J(t, x; u^*) = v(t, x)$, and $u^*$ is optimal.

The theorem also holds with an open set $O \subseteq \mathbb{R}^n$ in the place of $\mathbb{R}^n$, for starts in $O$ and controls whose states stay in $O$, if the bound on $w$ is replaced by $\mathbb{E} \sup_{t \le s \le T} \lvert w(s, X_s) \rvert < \infty$ for these states.
:::

The first part says that a smooth supersolution of @eq:hjb-hjb lies below every cost. Hypothesis 2 says that $\alpha^*(s, y)$ attains the infimum in @eq:hjb-hjb. We name a result of this kind a **verification theorem**: it verifies that a candidate is the value.

::: proof
Let $u$ be admissible and of finite cost from $(t, x)$, with the state $X$. The bound on $w$ and the moments of $X$ give $\mathbb{E} \sup_s \lvert w(s, X_s) \rvert \le C (1 + \mathbb{E} \sup_s \lvert X_s \rvert^\ell) < \infty$, so it is enough to prove the form with $O$, where $O = \mathbb{R}^n$ is allowed.

*Localization.* For $n \ge 1$ with $1/n < T - t$, let $\tau_n$ be the first time $s \ge t$ at which $\lvert X_s \rvert \ge n$, or the distance from $X_s$ to the complement of $O$ is at most $1/n$, or $\int_t^s \lvert \sigma(X_r, u_r) \rvert^2 \, dr \ge n$; put $\tau_n = T - 1/n$ if this time is later. These are stopping times (@def:ctm-stopping-time). The paths of $X$ are continuous and stay in $O$, and $\int_t^T \lvert \sigma(X_r, u_r) \rvert^2 \, dr < \infty$ almost surely, since the stochastic integral in @eq:hjb-state exists. So for almost every $\omega$, $\tau_n = T - 1/n$ for all large $n$, and $\tau_n \to T$.

*Itô's formula.* On $[0, T - 1/n] \times O$ the function $w$ agrees with a function in $C^{1, 2}(\mathbb{R} \times O)$: reflect it in the time at $0$ and at $T - 1/n$ as in Section 3.4, and multiply by a smooth function of the time that is $1$ on $[0, T - 1/n]$ and vanishes near the ends of the larger interval. So @cor:itof-time, applied to the processes after the time $t$, gives
$$ w(\tau_n, X_{\tau_n}) = w(t, x) + \int_t^{\tau_n} \big( \partial_t w + L^{u_s} w \big)(s, X_s) \, ds + \int_t^{T} \mathbf{1}_{s \le \tau_n} \nabla w(s, X_s)^{\top} \sigma(X_s, u_s) \, dB_s , $$
where we used @prop:itoi-stopping (3) for the last term. Up to $\tau_n$ the state lies in the compact set of points of $O$ with $\lvert y \rvert \le n$ and the distance at least $1/n$ from the complement, where $\lvert \nabla w \rvert$ is bounded on $[0, T - 1/n]$, say by $A_n$. So the integrand has $\mathbb{E} \int_t^T \mathbf{1}_{s \le \tau_n} \lvert \nabla w^{\top} \sigma \rvert^2 \, ds \le A_n^2 \, n$, and the stochastic integral has the mean $0$ (@thm:itoi-integral). Taking means and using hypothesis 1,
$$ \mathbb{E} \, w(\tau_n, X_{\tau_n}) \ge w(t, x) - \mathbb{E} \int_t^{\tau_n} f(X_s, u_s) \, ds . $$ {#eq:hjb-verification-step}

*The limit.* As $n \to \infty$, $w(\tau_n, X_{\tau_n}) \to w(T, X_T) = g(X_T)$ almost surely, because $w$ is continuous on $[0, T] \times O$ and $X$ is continuous. These variables are bounded by $\sup_s \lvert w(s, X_s) \rvert$, which is integrable. The integrals $\int_t^{\tau_n} f(X_s, u_s) \, ds$ tend to $\int_t^T f(X_s, u_s) \, ds$ and are bounded by $\int_t^T \lvert f(X_s, u_s) \rvert \, ds$, which is integrable because the cost is finite. Dominated convergence (@thm:mct-dominated) in @eq:hjb-verification-step gives $\mathbb{E} \, g(X_T) \ge w(t, x) - \mathbb{E} \int_t^T f(X_s, u_s) \, ds$, that is, $w(t, x) \le J(t, x; u)$. Taking the infimum over $u$ gives $w \le v$.

For part 2, run the same steps with $u^*$. By hypothesis 2 the drift term equals $-\int_t^{\tau_n} f(X^*_s, u^*_s) \, ds$, so @eq:hjb-verification-step holds with equality, and so does its limit: $w(t, x) = J(t, x; u^*)$. With part 1, $v(t, x) \le J(t, x; u^*) = w(t, x) \le v(t, x)$.
:::

The proof needs no continuity of $v$, no measurable selection and no dynamic programming principle. Its price is the guess: one must find a smooth solution. The next three sections find one in closed form.

::: example ex:hjb-verification-simple (A control that is worth nothing)
Let $n = m = 1$, $U = \mathbb{R}$, $dX = u \, dt + dB$, $f(x, u) = u^2$ and $g(x) = x$. Equation @eq:hjb-hjb reads $\partial_t w + \frac12 \partial_{xx} w + \inf_u (u \, \partial_x w + u^2) = 0$, and the infimum is $-(\partial_x w)^2/4$, at $u = -\partial_x w/2$. Try $w = x + c(t)$: the equation becomes $c' - \frac14 = 0$, so $c(t) = -(T - t)/4$. The Markov control $\alpha^* = -\frac12$ is constant, hence admissible, and the theorem gives $v(t, x) = x - (T - t)/4$. Pushing down at the rate $\frac12$ costs $\frac14$ per unit of time and saves $\frac12$ per unit of time.
:::

::: check chk:hjb-verification
1. In @ex:hjb-verification-simple, compute $J(t, x; u)$ for the constant control $u = -1$, and check that it is larger than $v(t, x)$.
2. Why does the proof stop at $T - 1/n$, and not at $T$?
:::
