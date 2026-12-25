---
title: Generalized solutions
---

The formula $u(x, t) = g(x - bt)$ makes sense for every function $g$. For a cloud with a sharp edge, $g$ is the indicator of a set. Then $u$ has no derivatives at the edge, and @eq:pfo-constant cannot be checked there. But the physical statement is the same as before: the cloud moves with the velocity $b$.

One way out is to test the equation instead of differentiating $u$. Let $\psi$ be of class $C^1$ on $\mathbb{R}^n \times [0, \infty)$ with compact support; its values at $t = 0$ need not be $0$. Let $u$ be a $C^1$ solution of @eq:pfo-constant. Multiply the equation by $\psi$ and integrate by parts in every variable. The only boundary term comes from $t = 0$:
$$ \int_0^\infty \int_{\mathbb{R}^n} u \, (\psi_t + b \cdot \nabla \psi) \, dx \, dt + \int_{\mathbb{R}^n} g(x) \psi(x, 0) \, dx = 0 . $$ {#eq:pfo-integrated}
All derivatives are now on $\psi$. The equation makes sense when $u$ and $g$ are [[locally-integrable-function|locally integrable]]. We say that $u$ solves the transport equation in the integrated sense, with the initial value $g$, if @eq:pfo-integrated holds for every such $\psi$.

::: proposition prop:pfo-integrated (Rough initial values) {lean="none: Mathlib has no weak solutions of the transport equation tested against C1 functions with compact support"}
Let $b \in \mathbb{R}^n$, and let $g$ be locally integrable on $\mathbb{R}^n$. Then $u(x, t) = g(x - bt)$ solves @eq:pfo-integrated for every $C^1$ function $\psi$ on $\mathbb{R}^n \times [0, \infty)$ with compact support. Conversely, if $u$ is locally integrable on $\mathbb{R}^n \times [0, \infty)$ and solves @eq:pfo-integrated for all these $\psi$, then $u(x, t) = g(x - bt)$ for almost every $(x, t)$.
:::

::: proof
Move with the wind: let $v(y, t) = u(y + bt, t)$ and $\eta(y, t) = \psi(y + bt, t)$. Then $\eta_t = \psi_t + b \cdot \nabla \psi$ at the point $(y + bt, t)$. The map $(y, t) \mapsto (y + bt, t)$ is linear with the determinant $1$, so @eq:pfo-integrated becomes
$$ \int_0^\infty \int_{\mathbb{R}^n} v(y, t) \, \eta_t(y, t) \, dy \, dt + \int_{\mathbb{R}^n} g(y) \eta(y, 0) \, dy = 0 . $$ {#eq:pfo-moving-frame}
As $\psi$ runs through all $C^1$ functions with compact support, so does $\eta$. Since $\eta$ is $0$ for large $t$, we have $\int_0^\infty \eta_t \, dt = -\eta(y, 0)$. By Fubini's theorem (@thm:fub-fubini)
$$ \int_0^\infty \int_{\mathbb{R}^n} g(y) \eta_t(y, t) \, dy \, dt = -\int_{\mathbb{R}^n} g(y) \eta(y, 0) \, dy . $$
So @eq:pfo-moving-frame holds for $v(y, t) = g(y)$. This is the first claim.

Conversely, let $u$ solve @eq:pfo-integrated, and let $w(y, t) = v(y, t) - g(y)$. The last two equations give $\iint w \, \eta_t = 0$ for all $\eta$. Let $\chi$ be a $C^1$ function with compact support in $\mathbb{R}^n \times (0, \infty)$. The function $\eta(y, t) = -\int_t^\infty \chi(y, s) \, ds$ is of class $C^1$ with compact support in $\mathbb{R}^n \times [0, \infty)$, and $\eta_t = \chi$. So $\iint w\chi = 0$ for all such $\chi$.

This implies $w = 0$ almost everywhere. Let $K \subset \mathbb{R}^n \times (0, \infty)$ be compact, and let $K' \subset \mathbb{R}^n \times (0, \infty)$ be a compact set that contains all points at distance at most $\delta$ from $K$, for some $\delta > 0$. Let $w_0 = w$ on $K'$ and $0$ elsewhere, which is an integrable function. For a mollifier $(\zeta_\varepsilon)$ with $\varepsilon < \delta$ and a point $p \in K$, the convolution $w_0 * \zeta_\varepsilon(p)$ is $\iint w\chi$ with $\chi(q) = \zeta_\varepsilon(p - q)$, so it is $0$. By @prop:lsp-mollify, $w_0 * \zeta_\varepsilon \to w_0$ in $L^1$, so $w = 0$ almost everywhere on $K$. Countably many sets $K$ cover $\mathbb{R}^n \times (0, \infty)$. Hence $v(y, t) = g(y)$ almost everywhere, which is $u(x, t) = g(x - bt)$.
:::

So the integrated equation has exactly one solution for each $g$, up to a set of measure $0$. For $g$ of class $C^1$ it is the solution of @prop:pfo-constant. For $g$ in $L^p(\mathbb{R}^n)$ with $1 \le p < \infty$ the norm $\lVert u(\cdot, t) \rVert_p$ is constant, and $u(\cdot, t) \to g$ in $L^p$ as $t \to 0$, because translation is continuous in $L^p$ (@prop:lsp-translation).

::: example ex:pfo-jump (A jump moves with the speed $b$)
Let $n = 1$, let $g = 1$ for $x < 0$ and $g = 0$ for $x > 0$. By @prop:pfo-integrated the solution is $1$ for $x < bt$ and $0$ for $x > bt$. Could the jump move with another speed $s$? Let $u = 1$ for $x < st$ and $0$ for $x > st$. For an interval $[\alpha, \beta]$ around the jump the amount in it, $\int_\alpha^\beta u \, dx = st - \alpha$, grows at the rate $s$. The flow through the left end brings in $b \cdot 1$ and nothing leaves at the right end. So the balance needs $s = b$, and the proposition says the same.
:::

Jumps in the initial values stay jumps of the same size, and corners stay corners. The equation does not smooth anything, in contrast to the heat equation of Chapter 5.

For a nonlinear equation such as $u_t + uu_x = 0$, one can also write an integrated equation, from the balance law $u_t + (\frac12 u^2)_x = 0$. It lets the solution go on after the time $T$ of @thm:pfo-breaking, with a jump. But then uniqueness fails, and one needs a further condition to select a solution. Chapter 10 treats this problem.

::: check chk:pfo-generalized
1. Let $g(x) = |x|$ on $\mathbb{R}$. On which set does $u(x, t) = g(x - bt)$ satisfy @eq:pfo-constant in the usual sense?
2. Compute the left side of @eq:pfo-integrated for $n = 1$, $b = 0$, $u = 1$ and $g = 0$. Which $\psi$ show that $u$ is not a solution with this $g$?
3. Let $g_k \to g$ uniformly, with $g_k \in C^1(\mathbb{R}^n)$. Show that the solutions with initial values $g_k$ converge uniformly to $g(x - bt)$.
:::
