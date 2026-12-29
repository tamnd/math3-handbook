---
title: "The backward equation"
---

Let $X$ be an Itô diffusion with the generator $\mathcal{L}$. For a bounded Borel function $f$ let
$$ P_t f(x) = \mathbb{E}_x f(X_t) = \mathbb{E} f(X^x_t) , \qquad t \ge 0 , $$
as in @eq:ssde-semigroup. Chapter 5 showed that $P_t f$ is bounded and continuous when $f$ is (@prop:ssde-feller), and that $P_{t + s} = P_t P_s$ (@thm:ssde-markov).

::: proposition prop:fkac-backward-derivative (The derivative of the semigroup)
Let $f \in C^2_c(\mathbb{R}^d)$. For every $x$ the function $t \mapsto P_t f(x)$ is in $C^1[0, \infty)$, and
$$ \begin{gathered} P_t f(x) - f(x) = \int_0^t P_s \mathcal{L} f(x) \, ds , \\ \partial_t P_t f(x) = P_t \mathcal{L} f(x) . \end{gathered} $$ {#eq:fkac-backward-derivative}
:::

::: proof
Part 1 of @thm:fkac-dynkin with $\tau = t$ gives $\mathbb{E}_x f(X_t) = f(x) + \mathbb{E}_x \int_0^t \mathcal{L} f(X_s) \, ds$. As $\mathcal{L} f$ is bounded and continuous, Fubini's theorem (@thm:fub-fubini) gives the first identity, and dominated convergence makes $s \mapsto P_s \mathcal{L} f(x)$ continuous. The fundamental theorem of calculus gives the second identity.
:::

The derivative in @eq:fkac-backward-derivative puts $\mathcal{L}$ on $f$. The backward equation puts it on $u(t, \cdot) = P_t f$:
$$ \partial_t u = \mathcal{L} u , \qquad u(0, \cdot) = f . $$ {#eq:fkac-backward}
Formally the two agree, since $P_h P_t f = P_t P_h f$, but a proof needs $P_t f \in C^2$. The next theorem goes the other way: a solution of @eq:fkac-backward is the mean $P_t f$.

::: theorem thm:fkac-backward (The backward equation)
Let $f$ be bounded and continuous on $\mathbb{R}^d$. Let $u$ be bounded and continuous on $[0, \infty) \times \mathbb{R}^d$, in $C^{1,2}((0, \infty) \times \mathbb{R}^d)$, with $\partial_t u = \mathcal{L} u$ on $(0, \infty) \times \mathbb{R}^d$ and $u(0, \cdot) = f$. Then $u(t, x) = \mathbb{E}_x f(X_t)$ for all $t \ge 0$ and $x \in \mathbb{R}^d$.
:::

::: proof
Fix $t > 0$ and $x$, and let $0 < \varepsilon < t$. The function $v(s, y) = u(t - s, y)$ is in $C^{1,2}$ on $(-\infty, t) \times \mathbb{R}^d$, with $(\partial_s + \mathcal{L}) v = 0$ there. Take $\chi \in C^\infty(\mathbb{R})$ with $\chi = 1$ on $(-\infty, t - \varepsilon/2]$ and $\chi = 0$ on $[t - \varepsilon/4, \infty)$, and for $R > \lvert x \rvert$ take $\psi_R \in C^\infty_c(\mathbb{R}^d)$ with $\psi_R = 1$ on $\lvert y \rvert \le R + 1$. Then $g = \chi \psi_R v$, with $g = 0$ for $s \ge t$, is in $C^{1,2}(\mathbb{R} \times \mathbb{R}^d)$, vanishes for large $\lvert y \rvert$, and equals $v$ near $(-\infty, t - \varepsilon] \times \{\lvert y \rvert \le R\}$.

Let $\tau_R = \inf\{s : \lvert X_s \rvert \ge R\}$, a stopping time by @prop:ctm-hitting-times, and $\tau = (t - \varepsilon) \wedge \tau_R$. Up to $\tau$ the integrand in part 2 of @thm:fkac-dynkin is $0$, so
$$ \mathbb{E}_x v(\tau, X_\tau) = \mathbb{E}_x g(\tau, X_\tau) = g(0, x) = u(t, x) . $$
As $R \to \infty$, $\tau = t - \varepsilon$ for large $R$, and dominated convergence gives $u(t, x) = \mathbb{E}_x u(\varepsilon, X_{t - \varepsilon})$, since $u$ is bounded. As $\varepsilon \to 0$, $u(\varepsilon, X_{t - \varepsilon}) \to f(X_t)$ by the continuity of $u$, and dominated convergence gives $u(t, x) = \mathbb{E}_x f(X_t)$.
:::

So @eq:fkac-backward has at most one bounded solution in this class. Existence is a theorem of analysis, stated here without proof [@friedman1975b, Chapter 5]: let $b$ and $\sigma$ have bounded continuous first and second derivatives, and let $f \in C^2_b(\mathbb{R}^d)$. Then $u(t, x) = P_t f(x)$ is in $C^{1,2}([0, \infty) \times \mathbb{R}^d)$, its derivatives in $x$ up to the order $2$ are bounded on $[0, T] \times \mathbb{R}^d$ for each $T$, and $\partial_t u = \mathcal{L} u$.

The proof differentiates the flow of @thm:ssde-flow twice in $x$. Section 12.4 proves the case $X = B$ with a potential.

::: example ex:fkac-ou-backward (A step smoothed by the Ornstein-Uhlenbeck process)
Let $dX = -X \, dt + dB$ in dimension one, so $\mathcal{L} = -x \partial_x + \frac12 \partial_{xx}$. By @prop:ssde-ou, $X^x_t = x e^{-t} + s_t Z$ in law, with $Z$ standard normal and $s_t^2 = (1 - e^{-2t})/2$. For the step $f = \mathbf{1}_{(0, \infty)}$,
$$ \begin{aligned} u(t, x) &= \mathbb{P}(x e^{-t} + s_t Z > 0) = \Phi(g_t x) , \\ g_t &= \frac{e^{-t}}{s_t} , \qquad g_t^2 = \frac{2}{e^{2t} - 1} . \end{aligned} $$
Write $z = g_t x$. Then $\partial_x u = g_t \varphi(z)$ and $\partial_{xx} u = -z g_t^2 \varphi(z)$, so
$$ \begin{aligned} -x \partial_x u + \tfrac12 \partial_{xx} u &= -x g_t \varphi(z) \, (1 + \tfrac12 g_t^2) \\ &= -x g_t \varphi(z) \frac{e^{2t}}{e^{2t} - 1} . \end{aligned} $$
Differentiating $g_t^2$ gives $g_t \, g_t' = -2 e^{2t}/(e^{2t} - 1)^2$, so $\partial_t u = x g_t' \varphi(z)$ is the same, and $u$ solves @eq:fkac-backward for $t > 0$. The step $f$ is not continuous, so @thm:fkac-backward does not apply, but $u(t, x) \to f(x)$ for $x \ne 0$ (@fig:fkac-backward).
:::

::: figure fig:fkac-backward {fig=p6-fkac-backward width=0.75}
The solution $u(t, x) = \Phi(g_t x)$ of @ex:fkac-ou-backward on $[-3, 3]$, from the step $\mathbf{1}_{(0, \infty)}$ (thin line), at $t = 0.05$, $0.25$, $1$ and $3$. Each curve passes through $\frac12$ at $x = 0$. At $t = 3$ the curve rises only from $0.42$ to $0.58$, since the process has almost forgotten its start.
:::

::: check chk:fkac-backward
1. For $X = B$ in dimension one and $f(x) = x^2$, compute $P_t f$ and check @eq:fkac-backward and @eq:fkac-backward-derivative directly. Which hypothesis of @prop:fkac-backward-derivative fails, and why does the formula still hold?
2. In the proof of @thm:fkac-backward, why is the time cut off at $t - \varepsilon$ and not at $t$?
:::
