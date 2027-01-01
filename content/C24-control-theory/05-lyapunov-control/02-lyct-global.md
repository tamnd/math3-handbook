---
title: Stability from every start
---

The equation $x' = -x + x^2$ has the equilibrium $0$, with the linear part $-1$. So $0$ is asymptotically stable, and $V = x^2$ has $\dot V = -2x^2 + 2x^3 < 0$ for $0 < |x| < 1$. But the solution from $x(0) = 2$ is $x(t) = 2 / (2 - e^t)$, and it blows up at $t = \ln 2$. A Lyapunov function near $0$ says nothing about far starts. The swing-up of Section 5.1 must work from every start, so we need a global form of the theorems of Lyapunov and LaSalle.

## The definitions

In this section $f \colon \mathbb{R}^n \to \mathbb{R}^n$ is locally Lipschitz with $f(0) = 0$, and $\varphi_t(x)$ is the [[ode-flow|flow]] of $x' = f(x)$, as in @def:exu-flow. For a $C^1$ function $V$ we write $\dot V = \nabla V \cdot f$, as in N4.

::: definition def:lyct-global (Global asymptotic stability) {lean="none: a definition in words; no Lean tie is planned"}
1. The origin is **globally asymptotically stable** for $x' = f(x)$ if it is stable in the sense of @def:lyap-stable, and if for each $x \in \mathbb{R}^n$ the solution $\varphi_t(x)$ exists for all $t \ge 0$ and tends to $0$ as $t \to \infty$.
2. A function $V \colon \mathbb{R}^n \to \mathbb{R}$ is **radially unbounded** if $V(x) \to \infty$ as $|x| \to \infty$: for each $c$ there is an $R$ with $V(x) > c$ for $|x| > R$.
:::

For a continuous and radially unbounded $V$ each sublevel set
$$ \Omega_c = \{ x \in \mathbb{R}^n : V(x) \le c \} $$ {#eq:lyct-sublevel}
is closed and bounded, so it is compact. This is the whole use of the condition.

N4 states its theorems for a field of class $C^1$. Their proofs (@thm:lyap-stability, @lem:lyap-limit-set, @thm:lyap-lasalle) use only five facts. Solutions exist and are unique, and the flow property holds. The flow is continuous on an open set, a solution that stays in a compact set exists for all time, and the chain rule @eq:lyap-chain holds. All five hold for a locally Lipschitz field, by @thm:exu-maximal, @thm:exu-flow, @prop:dep-flow-continuous, @thm:exu-blowup and the chain rule for a $C^1$ function along a $C^1$ curve. So we use these three results of N4, and @def:lyap-function, for locally Lipschitz fields. This matters, because the laws of Sections 5.5 to 5.8 are often only locally Lipschitz.

## The global theorem

Section 11.7 uses laws that depend on the time, with a period $P > 0$. Then the closed loop is $x' = f(t, x)$ with $f(t + P, x) = f(t, x)$. The statement is the same, but the start time $t_0$ now matters, and the $\delta$ of stability must not depend on it. The trick is to make the time a point of a circle.

::: theorem thm:lyct-global (Global Lyapunov theorem) {lean="none: Mathlib has omegaLimit but no Lyapunov theory; no Lean tie is planned"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz with $f(0) = 0$. Let $V \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^1$ and radially unbounded, with $V(0) = 0$ and $V(x) > 0$ for $x \ne 0$.

1. If $\dot V(x) < 0$ for all $x \ne 0$, then the origin is globally asymptotically stable.
2. If $\dot V(x) \le 0$ for all $x$, and $x \equiv 0$ is the only solution $x \colon \mathbb{R} \to \mathbb{R}^n$ with $\dot V(x(t)) = 0$ for all $t \in \mathbb{R}$, then the origin is globally asymptotically stable.
3. (A periodic field.) In place of $f$ and $V$ above, let $P > 0$, and let $f \colon \mathbb{R} \times \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz in $(t, x)$ with $f(t + P, x) = f(t, x)$ and $f(t, 0) = 0$. Let $V \colon \mathbb{R} \times \mathbb{R}^n \to \mathbb{R}$ be of class $C^1$ with $V(t + P, x) = V(t, x)$ and $V(t, 0) = 0$. Let $w \colon \mathbb{R}^n \to \mathbb{R}$ be continuous and radially unbounded, with $w(0) = 0$, $w > 0$ off $0$ and $V(t, x) \ge w(x)$. Put $\dot V(t, x) = \partial_t V(t, x) + \nabla_x V(t, x) \cdot f(t, x)$, and assume that $\dot V \le 0$ and that $x \equiv 0$ is the only solution on $\mathbb{R}$ with $\dot V(t, x(t)) = 0$ for all $t$. Then for each $\varepsilon > 0$ there is a $\delta > 0$ such that for all $t_0 \in \mathbb{R}$ and $|x^0| < \delta$ the solution with $x(t_0) = x^0$ exists on $[t_0, \infty)$ and has $|x(t)| < \varepsilon$ there. Each solution exists on $[t_0, \infty)$ and tends to $0$.
:::

::: proof
Part 1 is a case of part 2. If $\dot V < 0$ off $0$ and $\dot V(x(t)) = 0$ for all $t$, then $x(t) = 0$ for all $t$. So we prove parts 2 and 3.

*All solutions exist for all $t \ge 0$.* Let $x^0 \in \mathbb{R}^n$ and $c = V(x^0)$, and let $x(t) = \varphi_t(x^0)$ on $[0, \omega_+)$. By @eq:lyap-chain the function $v(t) = V(x(t))$ has $v' = \dot V(x(t)) \le 0$, so $v(t) \le c$ and $x(t) \in \Omega_c$. The set $\Omega_c$ is compact, so $\omega_+ = \infty$ by @thm:exu-blowup. This also shows that $\Omega_c$ is positively invariant.

*Stability.* The function $V$ is a [[lyapunov-function|Lyapunov function]] at $0$ on $U = \mathbb{R}^n$ in the sense of @def:lyap-function. So $0$ is stable by @thm:lyap-stability.

*Convergence.* Apply @thm:lyap-lasalle with $U = \mathbb{R}^n$ and the compact, positively invariant set $\Omega = \Omega_c$. Let $E = \{ x \in \Omega_c : \dot V(x) = 0 \}$, and let $M$ be the largest invariant subset of $E$. Let $q \in M$. The orbit of $q$ lies in $M \subseteq \Omega_c$ for all times of its maximal interval, so this interval is $\mathbb{R}$ by @thm:exu-blowup, applied at both ends. Along the orbit $\dot V = 0$, because the orbit lies in $E$. By the hypothesis, $\varphi_t(q) = 0$ for all $t$, so $q = 0$. Hence $M \subseteq \{ 0 \}$. The theorem of LaSalle says that the distance from $x(t)$ to $M$ tends to $0$, so $x(t) \to 0$.

Part 3. *The $\delta$.* Let $\varepsilon > 0$ and let $m > 0$ be the minimum of $w$ on the sphere $|x| = \varepsilon$. The function $V$ is uniformly continuous on the compact set $[0, P] \times \overline{B}_\varepsilon$ and vanishes at $x = 0$. So there is a $\delta \in (0, \varepsilon)$ with $V(t, x) < m$ for $t \in [0, P]$ and $|x| < \delta$, and by the period for all $t$. Let $|x^0| < \delta$. Along the solution $V(t, x(t))$ does not increase, since its derivative is $\dot V \le 0$. If $|x(t_1)| = \varepsilon$ at a first time $t_1 > t_0$, then $m \le w(x(t_1)) \le V(t_1, x(t_1)) \le V(t_0, x^0) < m$. This is impossible. So $|x(t)| < \varepsilon$ on the maximal interval after $t_0$, and the interval is $[t_0, \infty)$ by @thm:exu-blowup.

*The field on a cylinder.* Put $\omega = 2\pi / P$. For $(c, s) \ne (0, 0)$ choose a real $\tau$ with $(c, s) = |(c, s)| (\cos \omega \tau, \sin \omega \tau)$. It is unique up to a multiple of $P$, so $f(\tau, x)$ and $V(\tau, x)$ do not depend on the choice. Near each point $\tau$ can be chosen as a $C^\infty$ function of $(c, s)$, a branch of the angle divided by $\omega$. Let $p(r) = 3r^2 - 2r^3$, and let $\rho(r) = 0$ for $r \le \frac13$, $\rho(r) = p(3r - 1)$ for $\frac13 \le r \le \frac23$ and $\rho(r) = 1$ for $r \ge \frac23$. Since $p(0) = 0$, $p(1) = 1$ and $p'(0) = p'(1) = 0$, the function $\rho$ is $C^1$. On $\mathbb{R}^{n+2}$ define
$$ F(c, s, x) = \big( -\omega s , \ \omega c , \ \rho(|(c, s)|) \, f(\tau, x) \big) , $$
with the last part $0$ where $|(c, s)| \le \frac13$. This field is locally Lipschitz on $\mathbb{R}^{n+2}$, and it is $C^1$ when $f$ is $C^1$. The first two equations rotate $(c, s)$ and keep $c^2 + s^2$ constant. So the cylinder $S = \{ c^2 + s^2 = 1 \}$ is invariant, and $\rho = 1$ on it. If $x$ solves $x' = f(t, x)$, then $z(t) = (\cos \omega t, \sin \omega t, x(t))$ solves $z' = F(z)$, since then $\tau = t$ up to a multiple of $P$. By uniqueness each solution in $S$ has this form, after a shift of time.

*LaSalle on the cylinder.* On the open set $Y = \{ \frac12 < c^2 + s^2 < 2 \}$ put $\tilde V(c, s, x) = V(\tau, x)$, a $C^1$ function. Along $z(t)$ above, $\tilde V(z(t)) = V(t, x(t))$, so $\nabla \tilde V \cdot F = \dot V(\tau, x) \le 0$ on $S$. Let $x^0$ and $t_0$ be given, put $z^0 = (\cos \omega t_0, \sin \omega t_0, x^0)$ and $C = \tilde V(z^0)$. The set $\Omega = \{ z \in S : \tilde V(z) \le C \}$ is closed, and it is bounded because $w(x) \le \tilde V(z) \le C$ and $w$ is radially unbounded. As in the first step of the proof of part 2, it is positively invariant. By @thm:lyap-lasalle the solution from $z^0$ tends to the largest invariant subset $M$ of $\{ z \in \Omega : \nabla \tilde V \cdot F = 0 \}$. A point of $M$ lies on a solution in $M$ on all of $\mathbb{R}$. It has the form $(\cos \omega t, \sin \omega t, x(t))$, where $x$ solves $x' = f(t, x)$ on $\mathbb{R}$ with $\dot V(t, x(t)) = 0$. By the hypothesis $x \equiv 0$. So $M$ lies in the circle where $x = 0$, and the solution $x(t)$ from $x(t_0) = x^0$ tends to $0$.
:::

::: example ex:lyct-duffing
Take $x_1' = x_2$, $x_2' = -x_1^3 - x_2$, a spring that gets stiffer with the stretch, with friction. Let $V = \frac14 x_1^4 + \frac12 x_2^2$. It is $C^1$, positive off $0$ and radially unbounded, and
$$ \dot V = x_1^3 x_2 + x_2 (-x_1^3 - x_2) = -x_2^2 \le 0 . $$
Part 1 does not apply, since $\dot V = 0$ on the whole $x_1$ axis. Let $x$ be a solution on $\mathbb{R}$ with $\dot V(x(t)) = 0$ for all $t$. Then $x_2 \equiv 0$, so $x_2' \equiv 0$, and $x_1^3 = -x_2' - x_2 = 0$. So $x \equiv 0$, and part 2 gives global asymptotic stability. The linear part at $0$ has the matrix with the rows $(0, 1)$ and $(0, -1)$, with the eigenvalue $0$, so @cor:lyap-linearization does not apply.
:::

For example, $x_1' = x_2$, $x_2' = -x_1 - (2 + \sin t) x_2$ with $V = \frac12 (x_1^2 + x_2^2)$ and $w = V$ has $\dot V = -(2 + \sin t) x_2^2 \le 0$. If $\dot V \equiv 0$ along a solution on $\mathbb{R}$, then $x_2 \equiv 0$, so $x_1 = -x_2' - (2 + \sin t) x_2 \equiv 0$. Part 3 of @thm:lyct-global applies with $P = 2\pi$, so the origin is stable with a $\delta$ that does not depend on $t_0$, and each solution tends to $0$.

## Without radial unboundedness

The condition $V \to \infty$ cannot be dropped, even when $\dot V < 0$ off $0$ and $V$ has derivatives of all orders.

::: example ex:lyct-not-proper
Take the system
$$ x' = -\frac{6x}{(1 + x^2)^2} + 2y , \qquad y' = -\frac{2(x + y)}{(1 + x^2)^2} $$ {#eq:lyct-not-proper}
and $V = x^2 / (1 + x^2) + y^2$. The function $V$ is $C^\infty$, $V(0) = 0$ and $V > 0$ off $0$. Since $\partial V / \partial x = 2x / (1 + x^2)^2$ and $\partial V / \partial y = 2y$, the two terms with $xy$ cancel, and
$$ \dot V = -\frac{12 x^2}{(1 + x^2)^4} - \frac{4 y^2}{(1 + x^2)^2} , $$
which is $< 0$ off $0$. So $0$ is asymptotically stable by @thm:lyap-asymptotic. But $V < 1 + y^2$, so $V$ is not radially unbounded, and the sets $\Omega_c$ with $c \ge 1$ are not bounded (@fig:lyct-not-proper).

We show that the solution from $(2, 4)$ does not tend to $0$. Let $\psi = (x - \sqrt 2) y$ and let $R$ be the open set of points with $x > \sqrt 2$ and $\psi > 2$. At the start $\psi = 4(2 - \sqrt 2) \approx 2.34$, so $(2, 4) \in R$.

*No solution leaves $R$ across the curve $\psi = 2$.* Along a solution, $\psi' = x' y + (x - \sqrt 2) y'$. At a point with $x > \sqrt 2$ and $\psi = 2$ we have $y = 2 / (x - \sqrt 2)$. Insert this and multiply by $(x - \sqrt 2)^2 (1 + x^2)^2 > 0$. Then $\psi'$ has the sign of
$$ 8 (1 + x^2)^2 - 12 x d - 2 x d^3 - 4 d^2 , \qquad d = x - \sqrt 2 . $$
Since $0 < d < x$, the three subtracted terms $12 x d + 2 x d^3 + 4 d^2$ together are at most $12 x^2 + 2 x^4 + 4 x^2 = 2x^4 + 16 x^2$. This is less than $8 x^4 + 16 x^2 + 8 = 8(1 + x^2)^2$. So $\psi' > 0$ at each such point.

*The solution exists for all $t \ge 0$.* Since $V$ decreases, $y^2 \le V(2, 4) = 0.8 + 16 = 16.8$, so $|y| < 4.1$. Also $6|x| / (1 + x^2)^2 \le 3$, because $2|x| \le 1 + x^2$. So $|x'| \le 3 + 8.2$, and on each bounded time interval the solution stays in a compact set. By @thm:exu-blowup it exists for all $t \ge 0$.

*The solution stays in $R$.* If not, let $t_1 > 0$ be the first time with $(x(t_1), y(t_1)) \notin R$. For $t < t_1$ we have $x > \sqrt 2$ and $\psi > 2$, so $y > 0$ and $x - \sqrt 2 = \psi / y > 2 / 4.1$. By continuity $x(t_1) - \sqrt 2 \ge 2 / 4.1 > 0$, so the point at $t_1$ can leave $R$ only with $\psi(t_1) = 2$. But $\psi(t) > 2 = \psi(t_1)$ for $t < t_1$ gives $\psi'(t_1) \le 0$, against the step above.

So $x(t) > \sqrt 2$ for all $t \ge 0$, and $V(x(t), y(t)) > 2/3$: the solution does not tend to $0$. It is not bounded either. Otherwise, by @lem:lyap-limit-set, it would have a limit point $q$, and as in the proof of @thm:lyap-lasalle, $\dot V(q) = 0$, so $q = 0$ and $V(q) = 0$. But $V(q) = \lim V(x(t), y(t)) \ge 2/3$. Since $y$ is bounded, $x(t)$ is not bounded.
:::

::: figure fig:lyct-not-proper {fig=c24-lyct-not-proper width=0.8}
The system @eq:lyct-not-proper. Level sets of $V = x^2/(1 + x^2) + y^2$ for the values $0.2$, $0.5$, $0.8$ and $1.2$: the first three are closed curves, and the last one is not bounded. The dashed curve is $\psi = (x - \sqrt 2) y = 2$, which no solution crosses downwards. The solution from $(2, 4)$ stays to the right of the line $x = \sqrt 2$.
:::


## Comparison functions

A bound with one function of the start and of the time says the same as global asymptotic stability. We need three classes of functions.

::: definition def:lyct-comparison (Comparison functions) {lean="none: a definition in words; no Lean tie is planned"}
1. A function $\alpha \colon [0, \infty) \to [0, \infty)$ is of *class $\mathcal{K}$* if it is continuous and strictly increasing with $\alpha(0) = 0$. It is of *class $\mathcal{K}_\infty$* if moreover $\alpha(r) \to \infty$ as $r \to \infty$.
2. A function $\beta \colon [0, \infty) \times [0, \infty) \to [0, \infty)$ is of *class $\mathcal{KL}$* if it is continuous, $\beta(\cdot, t)$ is of class $\mathcal{K}$ for each $t$, and for each $r$ the function $\beta(r, \cdot)$ does not increase and tends to $0$ as $t \to \infty$.
:::

These are the **comparison functions**. For example $r / (1 + r)$ is of class $\mathcal{K}$ but not $\mathcal{K}_\infty$, $r^2$ is of class $\mathcal{K}_\infty$, and $r e^{-t}$ and $r / (1 + rt)$ are of class $\mathcal{KL}$. For the last one, $\partial_r (r / (1 + rt)) = 1/(1 + rt)^2 > 0$.

::: theorem thm:lyct-kl (A bound of class KL) {lean="none: no Lean tie is planned"}
Let $f \colon \mathbb{R}^n \to \mathbb{R}^n$ be locally Lipschitz with $f(0) = 0$. The origin is globally asymptotically stable for $x' = f(x)$ if and only if there is a $\beta$ of class $\mathcal{KL}$ with
$$ |\varphi_t(x)| \le \beta(|x|, t) $$ {#eq:lyct-kl}
for all $x \in \mathbb{R}^n$ and all $t \ge 0$ of the maximal interval of $x$.
:::

The proof has four steps. First, the bound gives stability and attraction. Second, compactness and the continuity of the flow give, for each ball and each $\varepsilon$, one time after which all solutions from the ball are below $\varepsilon$. Third, the supremum $m(r, t)$ of the later values is a bound that need not be continuous. Fourth, averages in $t$ and in $r$ make it continuous, and the term $r e^{-t}$ makes it strictly increasing in $r$.

::: proof
*The bound gives stability.* Let $\beta$ be given. Each solution is bounded by $\beta(|x|, 0)$ on its maximal interval, so it exists for all $t \ge 0$ by @thm:exu-blowup. It tends to $0$, since $\beta(|x|, t) \to 0$. For stability let $\varepsilon > 0$. Since $\beta(\cdot, 0)$ is continuous with $\beta(0, 0) = 0$, there is a $\delta > 0$ with $\beta(\delta, 0) < \varepsilon$. For $|x| < \delta$ we get $|\varphi_t(x)| \le \beta(|x|, t) \le \beta(|x|, 0) < \beta(\delta, 0) < \varepsilon$.

*Uniform attraction.* Now let the origin be globally asymptotically stable. We claim: for each $r > 0$ and $\varepsilon > 0$ there is a time $T$ with $|\varphi_t(x)| < \varepsilon$ for all $|x| \le r$ and $t \ge T$. Let $\delta > 0$ be the number of stability for $\varepsilon$. For each $x$ with $|x| \le r$ there is a $t_x$ with $|\varphi_{t_x}(x)| < \delta$. The flow is continuous (@prop:dep-flow-continuous), so there is an open ball $N_x$ about $x$ with $|\varphi_{t_x}(y)| < \delta$ for $y \in N_x$. By the flow property and stability, $|\varphi_t(y)| < \varepsilon$ for $y \in N_x$ and $t \ge t_x$. Finitely many balls $N_x$ cover the compact ball $\overline{B}_r$, and $T$ is the largest of their $t_x$.

*A bound that need not be continuous.* For $r \ge 0$ and $t \ge 0$ put
$$ m(r, t) = \sup \{ |\varphi_s(x)| : |x| \le r , \ s \ge t \} . $$
This is finite: for $s \ge T$, with $T$ from the claim for $\varepsilon = 1$, the values are $< 1$, and on $[0, T] \times \overline{B}_r$ the flow is continuous on a compact set. The function $m$ does not decrease in $r$ and does not increase in $t$. By the claim, $m(r, t) \to 0$ as $t \to \infty$. By stability, $m(r, 0) \le \varepsilon$ when $r < \delta(\varepsilon)$, so $m(r, 0) \to 0$ as $r \to 0$. And $|\varphi_t(x)| \le m(|x|, t)$.

*Smoothing in $t$.* Put $m(r, s) = m(r, 0)$ for $s < 0$, and
$$ g(r, t) = \int_{t-1}^{t} m(r, s) \, ds . $$
The integrand is monotone in $s$, so the integral exists. Since $m(r, s) \ge m(r, t)$ for $s \le t$, we get $g(r, t) \ge m(r, t)$. Also $g(r, t) \le m(r, t - 1)$, so $g(r, t) \to 0$ as $t \to \infty$. The function $g$ does not increase in $t$, does not decrease in $r$, and $|g(r, t) - g(r, t')| \le 2 m(r, 0) |t - t'|$.

*Smoothing in $r$.* For $r > 0$ put
$$ h(r, t) = \frac1r \int_r^{2r} g(\sigma, t) \, d\sigma = \int_1^2 g(r\lambda, t) \, d\lambda , $$
and $h(0, t) = 0$. Since $g$ does not decrease in $\sigma$, we get $g(r, t) \le h(r, t) \le g(2r, t)$. So $h \ge m$, $h$ does not decrease in $r$, it does not increase in $t$, $h(r, t) \le m(2r, t - 1) \to 0$ as $t \to \infty$, and $h(r, t) \le m(2r, 0) \to 0$ as $r \to 0$, uniformly in $t$. Let $G(\varrho, t) = \int_0^\varrho g(\sigma, t) \, d\sigma$. For $\varrho, \varrho' \le R$,
$$ |G(\varrho, t) - G(\varrho', t')| \le m(R, 0) |\varrho - \varrho'| + 2 R \, m(R, 0) |t - t'| , $$
so $G$ is continuous. Hence $h(r, t) = (G(2r, t) - G(r, t)) / r$ is continuous for $r > 0$, and at $r = 0$ by the uniform bound.

*The function $\beta$.* Put $\beta(r, t) = h(r, t) + r e^{-t}$. It is continuous, and $\beta(0, t) = 0$. It is strictly increasing in $r$, because $h$ does not decrease in $r$ and $r e^{-t}$ increases. For each $r$ it does not increase in $t$, and it tends to $0$. So $\beta$ is of class $\mathcal{KL}$, and $|\varphi_t(x)| \le m(|x|, t) \le \beta(|x|, t)$.
:::

The step "uniform attraction" is where compactness enters. Without it, starts near the edge of a large ball could need longer and longer times.

## Barbalat's lemma

For a system that depends on the time without a period, LaSalle's principle is not available. A lemma of Barbalat often replaces it. We call it **Barbalat's lemma**.

::: lemma lem:lyct-barbalat (Barbalat's lemma) {lean="none: no Lean tie is planned"}
Let $g \colon [0, \infty) \to \mathbb{R}$ be uniformly continuous, and let $\int_0^t g(s) \, ds$ have a finite limit as $t \to \infty$. Then $g(t) \to 0$ as $t \to \infty$.
:::

::: proof
Suppose not. Then there are an $\varepsilon > 0$ and times $t_k \to \infty$ with $|g(t_k)| \ge \varepsilon$. By uniform continuity there is a $\delta > 0$ with $|g(s) - g(t)| < \varepsilon / 2$ for $|s - t| \le \delta$. On $[t_k, t_k + \delta]$ the function $g$ has the sign of $g(t_k)$ and $|g| > \varepsilon / 2$, so
$$ \Big| \int_{t_k}^{t_k + \delta} g(s) \, ds \Big| \ge \frac{\varepsilon \delta}{2} . $$
But the integral on the left is the difference of the values of $\int_0^t g$ at $t_k + \delta$ and at $t_k$. Both tend to the same limit, so the difference tends to $0$. This is a contradiction.
:::

::: example ex:lyct-adaptive
An unknown constant gain $\theta$ multiplies a known bounded continuous signal $\zeta(t)$. A simple adaptive law leads to the error equations
$$ e' = -e + \tilde\theta \, \zeta(t) , \qquad \tilde\theta' = -e \, \zeta(t) , $$
where $e$ is the error of the output and $\tilde\theta$ is the error of the estimate of $\theta$. Let $V = \frac12 (e^2 + \tilde\theta^2)$. Then $V' = -e^2 + e \tilde\theta \zeta - \tilde\theta e \zeta = -e^2 \le 0$. So $V$ does not increase, $e$ and $\tilde\theta$ stay bounded, and the solution of this linear system exists for all $t \ge 0$. Also $\int_0^t e^2 = V(0) - V(t) \le V(0)$, so this integral has a finite limit. The function $g = e^2$ has the derivative $2e(-e + \tilde\theta \zeta)$, which is bounded, so $g$ is uniformly continuous. By @lem:lyct-barbalat, $e(t) \to 0$. The error of the estimate need not tend to $0$: for $\zeta = 0$ it stays constant.
:::

The hypothesis of uniform continuity is needed. Let $g(t) = \sin(t^2)$. The substitution $u = t^2$ gives $\int_1^X \sin(t^2) \, dt = \int_1^{X^2} \sin u / (2 \sqrt u) \, du$, and an integration by parts gives
$$ \int_1^{Y} \frac{\sin u}{2 \sqrt u} \, du = \frac{\cos 1}{2} - \frac{\cos Y}{2 \sqrt Y} - \int_1^Y \frac{\cos u}{4 u^{3/2}} \, du . $$
The last integral converges absolutely, so $\int_0^t g$ has a finite limit. But $g(\sqrt{2\pi k + \pi/2}) = 1$ for each $k$, so $g(t) \not\to 0$. Here $g$ is not uniformly continuous: the points $\sqrt{2\pi k + \pi/2}$ and $\sqrt{2\pi k + 3\pi/2}$ come closer than each $\delta$, while $g$ takes the values $1$ and $-1$ there.

::: check chk:lyct-global
1. Is $V = x_1^2 + x_2^2 / (1 + x_2^2)$ radially unbounded? Find the set $\Omega_1$.
2. Use part 2 of @thm:lyct-global for $x_1' = x_2$, $x_2' = -x_1 - x_2^3$ with $V = \frac12 (x_1^2 + x_2^2)$.
3. For $x' = -x^3$ the solution is $\varphi_t(x) = x / \sqrt{1 + 2x^2 t}$. Show that $\beta(r, t) = r / \sqrt{1 + 2 r^2 t}$ is of class $\mathcal{KL}$.
4. The function $g(t) = 1/(1 + t)$ is uniformly continuous and tends to $0$, but $\int_0^t g$ has no finite limit. Does this contradict @lem:lyct-barbalat?
:::
