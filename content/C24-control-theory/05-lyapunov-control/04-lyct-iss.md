---
title: Input-to-state stability
---

The rod of Section 5.1 meets wind, and the motor makes errors. These enter the model as an input that nobody chooses. Compare two scalar systems. For $x' = -x + u$ with a continuous input $u$, the variation of constants gives $|x(t)| \le e^{-t} |x(0)| + \max_{0 \le s \le t} |u(s)|$, so a small input gives a small state. For $x' = -x + xu$ the input $u = 2$ gives $x' = x$, and the state grows without bound. Both systems are globally asymptotically stable for $u = 0$. This section names the property that the first system has and the second lacks, and gives a Lyapunov test for it.

## The definition

In this section $x' = f(x, u)$ is a [[control-system|control system]] in the sense of @def:fbck-control-system, with $X = \mathbb{R}^n$, $U = \mathbb{R}^m$ and $f(0, 0) = 0$. So $f$ is continuous on $\mathbb{R}^n \times \mathbb{R}^m$, and so is its derivative $D_x f$ in $x$. The controls are [[admissible-control|admissible controls]] on $[0, \infty)$ as in @def:fbck-admissible, and the solutions are [[caratheodory-solution|Carathéodory solutions]] as in @def:fbck-solution. For an admissible $u$ and $t > 0$ we write
$$ \lVert u \rVert_t = \operatorname{ess\,sup}_{[0, t]} |u| , \qquad \lVert u \rVert_0 = 0 . $$
A change of $u$ on a null set changes neither the solutions nor $\lVert u \rVert_t$.

::: definition def:lyct-iss (Input-to-state stability) {lean="none: a definition in words; no Lean tie is planned"}
The system $x' = f(x, u)$ is **input-to-state stable** if there are a function $\beta$ of class $\mathcal{KL}$ and a function $\gamma$ of class $\mathcal{K}$ with this property. For each $x^0 \in \mathbb{R}^n$ and each admissible control $u$ on $[0, \infty)$, the maximal solution with $x(0) = x^0$ lives on all of $[0, \infty)$, and
$$ |x(t)| \le \beta(|x^0|, t) + \gamma(\lVert u \rVert_t) \qquad (t \ge 0) . $$ {#eq:lyct-iss}
:::

The name is often shortened to ISS. With $u = 0$ the bound is @eq:lyct-kl for the field $f(\cdot, 0)$, which is of class $C^1$. So by @thm:lyct-kl an input-to-state stable system has a globally asymptotically stable origin for $u = 0$. If $u$ is bounded, then @eq:lyct-iss gives $|x(t)| \le \beta(|x^0|, t) + \gamma(\lVert u \rVert_\infty)$ for all $t$, with $\lVert u \rVert_\infty = \operatorname{ess\,sup}_{[0, \infty)} |u|$. So each solution is bounded, and its distance from $0$ is at most $\gamma(\lVert u \rVert_\infty)$ in the long run.

## Two lemmas on comparison functions

The test below works with the values $v(t) = V(x(t))$ of a Lyapunov function. Two lemmas turn bounds on $v$ into bounds on $|x|$.

::: lemma lem:lyct-sandwich (Bounds by functions of the norm) {lean="none: no Lean tie is planned"}
Let $V \colon \mathbb{R}^n \to \mathbb{R}$ be continuous and radially unbounded, with $V(0) = 0$ and $V(x) > 0$ for $x \ne 0$. Then there are functions $\alpha_1$ and $\alpha_2$ of class $\mathcal{K}_\infty$ with
$$ \alpha_1(|x|) \le V(x) \le \alpha_2(|x|) \qquad (x \in \mathbb{R}^n) . $$ {#eq:lyct-sandwich}
:::

::: proof
*The upper bound.* For $r \ge 0$ let $\psi_2(r)$ be the maximum of $V$ on the closed ball $\overline{B}_r$. It does not decrease, and $\psi_2(0) = 0$. It is continuous. Indeed, let $0 \le r < r' \le R$. For $|x| \le r'$ the point $y = (r/r') x$ has $|y| \le r$ and $|x - y| \le r' - r$. The function $V$ is uniformly continuous on $\overline{B}_R$, so $0 \le \psi_2(r') - \psi_2(r)$ is small when $r' - r$ is small. Put $\alpha_2(r) = \psi_2(r) + r$. It is continuous and strictly increasing, with $\alpha_2(0) = 0$ and $\alpha_2(r) \ge r$. So $\alpha_2$ is of class $\mathcal{K}_\infty$, and $V(x) \le \psi_2(|x|) \le \alpha_2(|x|)$.

*The lower bound.* For $r \ge 0$ let $\psi(r)$ be the infimum of $V$ on the set $|x| \ge r$. It does not decrease, and $\psi(r) \le V(x)$ for $|x| \ge r$, so $\psi(|x|) \le V(x)$. Also $\psi(r) \le V(r e_1) \to 0$ as $r \to 0$, and $\psi(r) \to \infty$ as $r \to \infty$, because $V$ is radially unbounded. Let $r > 0$. Choose $R > r$ with $V(x) > 1$ for $|x| > R$. On the compact set $r \le |x| \le R$ the function $V$ has a positive minimum $p$, so $\psi(r) \ge \min(1, p) > 0$. Now put $\alpha_1(0) = 0$ and
$$ \alpha_1(r) = \frac{r}{1 + r} \cdot \frac1r \int_0^r \psi(s) \, ds \qquad (r > 0) . $$
A monotone function is integrable on bounded intervals, so the integral exists and is continuous in $r$. The mean $m(r) = \frac1r \int_0^r \psi$ of a function that does not decrease does not decrease, it is positive for $r > 0$, and $m(r) \le \psi(r)$. Also $m(r) \ge \frac1r \int_{r/2}^r \psi \ge \frac12 \psi(r/2)$, so $m(r) \to \infty$, and $m(r) \to 0$ as $r \to 0$. The factor $r/(1 + r)$ is positive, strictly increasing and tends to $1$. So $\alpha_1$ is continuous and strictly increasing, with $\alpha_1(r) \to \infty$. It is of class $\mathcal{K}_\infty$, and $\alpha_1(|x|) \le m(|x|) \le \psi(|x|) \le V(x)$.
:::

::: lemma lem:lyct-comparison-ode (A scalar comparison) {lean="none: no Lean tie is planned"}
Let $\alpha_3$ be of class $\mathcal{K}$. There is a $\sigma$ of class $\mathcal{KL}$ with this property. Let $0 < T \le \infty$, and let $y \colon [0, T) \to [0, \infty)$ be absolutely continuous on each compact interval, with $y'(t) \le -\alpha_3(y(t))$ for almost every $t$. Then $y(t) \le \sigma(y(0), t)$ for all $t \in [0, T)$.
:::

::: proof
For $y > 0$ put $H(y) = \int_y^1 ds / \alpha_3(s)$. The integrand is continuous and positive on $(0, \infty)$, so $H$ is of class $C^1$ there and strictly decreasing, with $H' = -1/\alpha_3$. Let $\Lambda \in (0, \infty]$ be the limit of $H(y)$ as $y \to 0$. The image of $H$ is an open interval $(-\Lambda', \Lambda)$, and the inverse $H^{-1}$ on it is continuous and strictly decreasing, with $H^{-1}(s) \to 0$ as $s \to \Lambda$. Put $\sigma_0(r, t) = H^{-1}(H(r) + t)$ if $r > 0$ and $H(r) + t < \Lambda$, and $\sigma_0(r, t) = 0$ otherwise. Then put $\sigma(r, t) = \sigma_0(r, t) + r e^{-t}$.

We check that $\sigma$ is of class $\mathcal{KL}$. The function $\sigma_0$ is continuous where $H(r) + t < \Lambda$, and it tends to $0$ at the edge of this set, so it is continuous on $[0, \infty)^2$. Here $r \to 0$ is part of the edge, since $H(r) \to \Lambda$. For fixed $t$, $H(r) + t$ decreases in $r$, so $\sigma_0$ does not decrease in $r$, and the term $r e^{-t}$ makes $\sigma(\cdot, t)$ strictly increasing. For fixed $r > 0$, $\sigma_0(r, t)$ does not increase in $t$, and it tends to $0$: either $H(r) + t$ reaches $\Lambda < \infty$, or $H(r) + t \to \infty = \Lambda$ and $H^{-1}$ tends to $0$.

Now let $y$ be as in the lemma. Since $y' \le 0$ almost everywhere and $y$ is absolutely continuous, $y$ does not increase. If $y(0) = 0$, then $y \equiv 0$. Let $y(0) > 0$, and let $\tau$ be the first zero of $y$, or $\tau = T$ if there is none. For $t \ge \tau$ we have $y(t) = 0 \le \sigma(y(0), t)$. Let $0 \le t < \tau$. On $[0, t]$ the values of $y$ lie in $[y(t), y(0)]$, where $H$ is Lipschitz. So $z = H \circ y$ is absolutely continuous on $[0, t]$, and $z' = -y'/\alpha_3(y) \ge 1$ almost everywhere. Hence $H(y(t)) \ge H(y(0)) + t$. Since $H(y(t)) < \Lambda$, the definition of $\sigma_0$ applies, and $y(t) \le H^{-1}(H(y(0)) + t) \le \sigma(y(0), t)$, as $H^{-1}$ decreases.
:::

## A Lyapunov test

::: theorem thm:lyct-iss (A Lyapunov test for input-to-state stability) {lean="none: no Lean tie is planned"}
Let $x' = f(x, u)$ be as above. Let $V \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^1$ and radially unbounded, with $V(0) = 0$ and $V(x) > 0$ for $x \ne 0$. Let $\chi$ and $\alpha$ be of class $\mathcal{K}$, and assume that for all $x \in \mathbb{R}^n$ and $u \in \mathbb{R}^m$
$$ |x| \ge \chi(|u|) \quad \Longrightarrow \quad \nabla V(x) \cdot f(x, u) \le -\alpha(|x|) . $$ {#eq:lyct-iss-lyapunov}
Then the system is input-to-state stable.
:::

Such a $V$ is an *ISS Lyapunov function*. Outside the ball of radius $\chi(|u|)$ the function $V$ decreases, whatever the input does.

The proof has four steps. Along a solution, $v = V(x)$ is absolutely continuous, and it decreases at least at the rate $\alpha_3(v)$ while $v$ is above the level $\alpha_2(\chi(\lVert u \rVert_t))$. So once $v$ is at most a number $a$ that is not below this level, $v$ stays at most $a$. This keeps the solution in a compact set, so it exists for all time. Before $v$ reaches the level, @lem:lyct-comparison-ode bounds $v$. After that, $v$ does not pass the level again, and $\alpha_1^{-1}$ turns the two bounds into $\beta$ and $\gamma$.

::: proof
Let $\alpha_1$ and $\alpha_2$ be as in @lem:lyct-sandwich, and let $\sigma$ be the function of @lem:lyct-comparison-ode for $\alpha_3 = \alpha \circ \alpha_2^{-1}$, which is of class $\mathcal{K}$. Fix $x^0$ and an admissible $u$, and let $x$ be the maximal solution with $x(0) = x^0$, on $[0, T)$. Put $v(t) = V(x(t))$.

*The derivative of $v$.* On a compact interval $[0, s] \subseteq [0, T)$ the values of $x$ lie in a closed ball, where $V$ is Lipschitz, since it is $C^1$. So $v$ is absolutely continuous on $[0, s]$. At each $t$ where $x$ is differentiable with $x'(t) = f(x(t), u(t))$, the chain rule gives $v'(t) = \nabla V(x(t)) \cdot f(x(t), u(t))$. This holds for almost every $t$.

*A one-sided bound.* Let $0 < t_1 < T$, let $c = \lVert u \rVert_{t_1}$ and $b = \alpha_2(\chi(c))$. Then $|u(t)| \le c$ for almost every $t \in [0, t_1]$. Let $t$ be such a time, where also $v'(t)$ is as above, and let $v(t) > b$. Then $\alpha_2(|x(t)|) \ge v(t) > \alpha_2(\chi(c))$, so $|x(t)| > \chi(c) \ge \chi(|u(t)|)$. By @eq:lyct-iss-lyapunov and $|x(t)| \ge \alpha_2^{-1}(v(t))$,
$$ v'(t) \le -\alpha(|x(t)|) \le -\alpha_3(v(t)) \le 0 . $$ {#eq:lyct-iss-decrease}

*The trap.* Let $a \ge b$, and let $v(s_1) \le a$ for some $s_1 \in [0, t_1]$. We claim that $v \le a$ on $[s_1, t_1]$. Suppose that $v(s) > a$ for some $s \in (s_1, t_1]$, and let $s_0$ be the last time in $[s_1, s]$ with $v(s_0) \le a$. Then $v(s_0) = a$ by continuity, and $v > a \ge b$ on $(s_0, s]$. By @eq:lyct-iss-decrease, $v' \le 0$ almost everywhere on $(s_0, s]$, so $v(s) - v(s_0) = \int_{s_0}^s v' \le 0$. This contradicts $v(s) > a$.

*Existence for all time.* Suppose that $T < \infty$. For almost all $t$ in $[0, T]$ we have $|u(t)| \le c^* = \lVert u \rVert_T$. The trap with $s_1 = 0$ and $a = \max(v(0), \alpha_2(\chi(c^*)))$ gives $v(t) \le a$ for each $t_1 < T$ and each $t \le t_1$. So $x(t)$ stays in the compact set $\Omega_a$ of @eq:lyct-sublevel for all $t < T$. This contradicts part 3 of @thm:fbck-caratheodory. Hence $T = \infty$.

*The bound.* Fix $t_1 > 0$, with $c$ and $b$ as above. Let $\tau$ be the first time in $[0, t_1]$ with $v(\tau) \le b$, or $\tau = t_1$ if there is none. On $[0, \tau)$ we have $v > b$, so @eq:lyct-iss-decrease and @lem:lyct-comparison-ode on $[0, \tau)$ give $v(t) \le \sigma(v(0), t)$ there. If $v(\tau) \le b$, then the trap with $s_1 = \tau$ and $a = b$ gives $v(t_1) \le b$. Otherwise $\tau = t_1$, and by continuity $v(t_1) \le \sigma(v(0), t_1)$. In both cases
$$ v(t_1) \le \sigma(\alpha_2(|x^0|), t_1) + \alpha_2(\chi(c)) , $$
since $\sigma$ increases in its first argument and $v(0) \le \alpha_2(|x^0|)$. For a function $\rho$ of class $\mathcal{K}$ and $p, q \ge 0$ we have $\rho(p + q) \le \rho(2 \max(p, q)) \le \rho(2p) + \rho(2q)$. With $\rho = \alpha_1^{-1}$ and $|x(t_1)| \le \alpha_1^{-1}(v(t_1))$ this gives @eq:lyct-iss at $t = t_1$ with
$$ \beta(r, t) = \alpha_1^{-1}\big( 2 \sigma(\alpha_2(r), t) \big) , \qquad \gamma(s) = \alpha_1^{-1}\big( 2 \alpha_2(\chi(s)) \big) . $$
Here $\beta$ is of class $\mathcal{KL}$ and $\gamma$ is of class $\mathcal{K}$, since $\alpha_1^{-1}$ and $\alpha_2$ are of class $\mathcal{K}_\infty$. At $t = 0$ the bound @eq:lyct-iss holds too, since $\beta(r, 0) \ge r$. Indeed, @lem:lyct-comparison-ode at $t = 0$ gives $\sigma(p, 0) \ge p$, and $\alpha_1(r) \le \alpha_2(r)$, so $\beta(r, 0) \ge \alpha_1^{-1}(\alpha_2(r)) \ge r$.
:::

::: example ex:lyct-iss-cubic (A cubic decay with an input)
Take $x' = -x^3 + u$ on $\mathbb{R}$ and $V = \frac12 x^2$. Then $\nabla V \cdot f = -x^4 + xu \le -x^4 + |x| |u|$. If $|x| \ge (2|u|)^{1/3}$, then $|u| \le \frac12 |x|^3$, so $|x| |u| \le \frac12 x^4$ and $\nabla V \cdot f \le -\frac12 x^4$. So @eq:lyct-iss-lyapunov holds with $\chi(s) = (2s)^{1/3}$ and $\alpha(r) = \frac12 r^4$, and the system is input-to-state stable.

The proof gives explicit functions. Here we may take $\alpha_1 = \alpha_2 = \frac12 r^2$, so $\alpha_3(y) = \alpha(\sqrt{2y}) = 2y^2$. Then $H(y) = \frac1{2y} - \frac12$ and $\Lambda = \infty$, so $\sigma_0(r, t) = r / (1 + 2rt)$, and we may use $\sigma_0$ in place of $\sigma$ in the bound. This gives
$$ \beta(r, t) = \frac{\sqrt 2 \, r}{\sqrt{1 + r^2 t}} , \qquad \gamma(s) = \sqrt 2 \, (2s)^{1/3} = 2^{5/6} s^{1/3} \approx 1.782 \, s^{1/3} . $$
For $u = 0$ the true solution is $x^0 / \sqrt{1 + 2 (x^0)^2 t}$, which is smaller than $\beta(|x^0|, t)$. The constant $1.782$ is not sharp: a constant input $u = s$ has the equilibrium $s^{1/3}$, so no $\gamma$ is smaller than $s^{1/3}$ in the long run.
:::

@fig:lyct-iss shows a solution of this system with an input that is switched on and off.

::: figure fig:lyct-iss {fig=c24-lyct-iss width=0.9}
The system $x' = -x^3 + u$ from $x(0) = 2$, with $u = 0.5$ for $3 \le t \le 6$ and $u = 0$ otherwise. The state (solid) stays below the bound $\beta(2, t) + \gamma(\lVert u \rVert_t)$ of @ex:lyct-iss-cubic (dashed). The input is drawn dotted. After the input stops, the state returns to $0$, but the bound uses the largest input so far and stays up.
:::

## The converse, and linear systems

Sontag and Wang proved the converse of @thm:lyct-iss. Each input-to-state stable system has a smooth ISS Lyapunov function, in the form $\nabla V(x) \cdot f(x, u) \le -\alpha(|x|) + \gamma(|u|)$ for all $x$ and $u$, with $\alpha$ and $\gamma$ of class $\mathcal{K}_\infty$ [@sontag2008, Theorem 3.4, p. 179]. The survey works with locally Lipschitz $f$ and with measurable inputs that are bounded, outside a set of measure zero, on each bounded interval [@sontag2008, Section 2.3, p. 166]. We do not prove the converse. A bound of this form gives @eq:lyct-iss-lyapunov: if $|x| \ge \alpha^{-1}(2 \gamma(|u|))$, then $\gamma(|u|) \le \frac12 \alpha(|x|)$, and $\nabla V \cdot f \le -\frac12 \alpha(|x|)$.

For linear systems there is nothing more to check than the matrix.

::: proposition prop:lyct-iss-linear (Linear systems) {lean="none: no Lean tie is planned"}
Let $A \in \mathbb{R}^{n \times n}$ and $B \in \mathbb{R}^{n \times m}$. The system $x' = Ax + Bu$ is input-to-state stable if and only if $A$ is a [[hurwitz-matrix|Hurwitz matrix]].
:::

::: proof
*If $A$ is a Hurwitz matrix.* As in the proof of @thm:lyap-equation, choose $a > 0$ below the distance of the eigenvalues from the imaginary axis. The matrix $A + aI$ has its eigenvalues in the open left half plane, so $e^{t(A + aI)} \to 0$ by @cor:jor-stability, and it is bounded on $[0, \infty)$, by $M \ge 1$. By @lem:lsys-exp-commute, $\lVert e^{tA} \rVert \le M e^{-at}$ for $t \ge 0$. The function $e^{(t - s)A}$ solves $\partial_t \Phi = A \Phi$ with the value $I$ at $t = s$, so it is the principal matrix of @prop:fbck-linear for the constant matrix $A$. That proposition, with $b(t) = Bu(t)$, gives a solution on all of $[0, \infty)$, and @eq:fbck-variation gives
$$ x(t) = e^{tA} x^0 + \int_0^t e^{(t - s)A} B u(s) \, ds . $$
For almost every $s \in [0, t]$ we have $|Bu(s)| \le \lVert B \rVert \lVert u \rVert_t$. So
$$ |x(t)| \le M e^{-at} |x^0| + \int_0^t M e^{-a(t - s)} \lVert B \rVert \lVert u \rVert_t \, ds \le M e^{-at} |x^0| + \frac{M \lVert B \rVert}{a} \lVert u \rVert_t . $$
This is @eq:lyct-iss with $\beta(r, t) = M e^{-at} r$ and $\gamma(s) = (1 + M \lVert B \rVert / a) s$. The term $1$ makes $\gamma$ strictly increasing also when $B = 0$.

*If the system is input-to-state stable.* Take $u = 0$. Then $|e^{tA} x^0| \le \beta(|x^0|, t) \to 0$ for each real $x^0$. Let $\lambda$ be an eigenvalue of $A$ with an eigenvector $w = p + iq$, where $p$ and $q$ are real. Then $e^{tA} w = e^{\lambda t} w$, and
$$ e^{\operatorname{Re} \lambda \, t} |w| = |e^{tA} w| \le |e^{tA} p| + |e^{tA} q| \to 0 . $$
So $\operatorname{Re} \lambda < 0$, and $A$ is a Hurwitz matrix.
:::

The system $x' = -x + xu$ of the opening is not linear, and the proposition does not apply. It is not input-to-state stable. For $u = 0$ the origin is globally asymptotically stable, with $V = \frac12 x^2$ and $\dot V = -x^2$. But the constant input $u = 2$ gives $x(t) = x^0 e^t$. An estimate @eq:lyct-iss would give $|x(t)| \le \beta(|x^0|, 0) + \gamma(2)$ for all $t$, which fails for each $x^0 \ne 0$. So by @thm:lyct-iss no function $V$ satisfies @eq:lyct-iss-lyapunov for this system.

## Cascades

Input-to-state stability is made for connections. If the input of one system is the state of another, then the two together are stable.

::: theorem thm:lyct-cascade (Cascades) {lean="none: no Lean tie is planned"}
Let $f \colon \mathbb{R}^n \times \mathbb{R}^p \to \mathbb{R}^n$ be of class $C^1$ with $f(0, 0) = 0$, and let $x' = f(x, z)$ be input-to-state stable, with the input $z$. Let $g \colon \mathbb{R}^p \to \mathbb{R}^p$ be locally Lipschitz with $g(0) = 0$, and let the origin be globally asymptotically stable for $z' = g(z)$. Then $(0, 0)$ is globally asymptotically stable for
$$ x' = f(x, z) , \qquad z' = g(z) . $$ {#eq:lyct-cascade}
:::

::: proof
The field $(f, g)$ of @eq:lyct-cascade is locally Lipschitz. Let $\beta_x$ and $\gamma$ be the functions of @def:lyct-iss for the first system, and let $\beta_z$ be the function of @thm:lyct-kl for $z' = g(z)$. Fix a start $(x^0, z^0)$. The solution $z(t)$ with $z(0) = z^0$ exists for all $t \ge 0$, with $|z(t)| \le \beta_z(|z^0|, t)$. It is continuous, so it is an admissible control on $[0, \infty)$. By @def:lyct-iss the solution $x$ of $x' = f(x, z(t))$ with $x(0) = x^0$ exists on $[0, \infty)$. Its integrand $f(x(t), z(t))$ is continuous, so $x$ is of class $C^1$ by @eq:fbck-integral-form. So $(x, z)$ is the solution of @eq:lyct-cascade from $(x^0, z^0)$, by uniqueness. Since $\lVert z \rVert_t \le \beta_z(|z^0|, 0)$,
$$ |x(t)| \le \beta_x(|x^0|, t) + \gamma\big( \beta_z(|z^0|, 0) \big) \le R \qquad (t \ge 0) , $$ {#eq:lyct-cascade-bound}
where $R = \beta_x(|x^0|, 0) + \gamma(\beta_z(|z^0|, 0))$.

*Stability.* Let $\varepsilon > 0$. The functions $\beta_x(\cdot, 0)$, $\beta_z(\cdot, 0)$ and $\gamma$ are continuous and vanish at $0$. So there is a $\delta > 0$ with $\beta_x(\delta, 0) + \gamma(\beta_z(\delta, 0)) < \varepsilon / 2$ and $\beta_z(\delta, 0) < \varepsilon / 2$. If $|(x^0, z^0)| < \delta$, then $|x^0|, |z^0| < \delta$, and @eq:lyct-cascade-bound gives $|x(t)| + |z(t)| < \varepsilon$ for all $t \ge 0$.

*Attraction.* Let $t > 0$ and $s = t/2$. The functions $\tilde x(\tau) = x(s + \tau)$ and $\tilde z(\tau) = z(s + \tau)$ satisfy @eq:fbck-integral-form from $\tau = 0$. So $\tilde x$ is the solution from $x(s)$ for the input $\tilde z$, a restart at the time $s$. The bound @eq:lyct-iss for it at $\tau = s$, with $|x(s)| \le R$ and $|\tilde z(\tau)| \le \beta_z(|z^0|, s)$ for $\tau \ge 0$, gives
$$ |x(t)| \le \beta_x(R, t/2) + \gamma\big( \beta_z(|z^0|, t/2) \big) . $$
Both terms tend to $0$ as $t \to \infty$, and so does $|z(t)|$.
:::

Without input-to-state stability the cascade can fail, even when each part is stable by itself. The system
$$ x' = -x + x^2 z , \qquad z' = -z $$
is @eq:lyap-basin-system of @ex:lyap-basin. For $z = 0$ the first equation is $x' = -x$, and the second equation is stable. The first equation is not input-to-state stable: the constant input $z = 1$ gives $x' = -x + x^2$, whose solution from $x = 2$ blows up at $t = \ln 2$, as in Section 5.2. The cascade fails too. The product $w = xz$ satisfies
$$ w' = (-x + x^2 z) z - xz = -2w + w^2 . $$
For $w(0) = w_0 > 2$ its solution is $w(t) = 2 w_0 / (w_0 - (w_0 - 2) e^{2t})$, which blows up at $t = \frac12 \ln (w_0 / (w_0 - 2))$. Since $z(t) = z(0) e^{-t}$ stays bounded, $x = w/z$ blows up at the same time. @ex:lyap-basin finds the whole basin, $x z < 2$.

::: check chk:lyct-iss
1. Show from the variation of constants that $x' = -x + u$ satisfies @eq:lyct-iss with $\beta(r, t) = r e^{-t}$ and $\gamma(s) = s$.
2. Find $\chi$ and $\alpha$ for $x' = -x - x^3 + xu$ with $V = \frac12 x^2$, and conclude that this system is input-to-state stable.
:::
