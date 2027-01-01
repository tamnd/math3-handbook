---
title: Safe sets and barrier functions
---

The earlier sections bring the state to a point. Often the first task is weaker: the state must stay in a safe set. Take $x' = u$ on $\mathbb{R}$ with the safe set $x \le 1$, and suppose that we want the control $w = 1$. Change the control to $k(x) = \min \{ 1, \, 1 - x \}$. From $x(0) = 0$ the solution is $x(t) = 1 - e^{-t}$. It moves to the right as wanted, and it never reaches the edge $x = 1$. This section asks when a set is invariant, and how to change a wanted law by the least amount so that a safe set becomes invariant.

As in @def:exu-invariant, a set $C$ is positively invariant for $x' = F(x)$ if each solution with $x(0) \in C$ stays in $C$ for all $t \ge 0$ in its interval of existence.

## Nagumo's theorem

The safe sets here have the form $C = \{ x : h(x) \ge 0 \}$. On the edge $h = 0$ the gradient $\nabla h$ points into $C$. So the field must not point out of $C$ there.

::: theorem thm:lyct-nagumo (Invariance of a set with a smooth edge) {lean="none: no Lean tie is planned"}
Let $X \subseteq \mathbb{R}^n$ be open, let $F \colon X \to \mathbb{R}^n$ be locally Lipschitz, and let $h \colon X \to \mathbb{R}$ be of class $C^2$. Put $C = \{ x \in X : h(x) \ge 0 \}$, and assume that $\nabla h(x) \ne 0$ at each $x \in X$ with $h(x) = 0$. Then $C$ is positively invariant for $x' = F(x)$ if and only if
$$ \nabla h(x) \cdot F(x) \ge 0 \qquad \text{for all } x \in X \text{ with } h(x) = 0 . $$ {#eq:lyct-nagumo}
:::

This is **Nagumo's theorem**, in the form for a set with a smooth edge. The condition looks only at the edge, and it permits a field that is tangent to the edge. Ames and his coauthors trace the study of safety back to Nagumo, who gave necessary and sufficient conditions for set invariance in the 1940s [@ames2019, Section I.A].

::: proof
*Necessity.* Let $h(x_0) = 0$ and $\nabla h(x_0) \cdot F(x_0) < 0$. Let $x$ be the solution with $x(0) = x_0$. The derivative of $h(x(t))$ at $t = 0$ is $\nabla h(x_0) \cdot F(x_0) < 0$, and $h(x(0)) = 0$. So $h(x(t)) < 0$ for all small $t > 0$, and $C$ is not positively invariant.

*Sufficiency, step 1: a strict condition.* Let $F_1 \colon X \to \mathbb{R}^n$ be locally Lipschitz with $\nabla h \cdot F_1 > 0$ at each point with $h = 0$. We show that $C$ is positively invariant for $x' = F_1(x)$. Let $y$ be a solution with $y(0) \in C$, and suppose that $h(y(t_1)) < 0$ for some $t_1 > 0$. Let $\tau$ be the supremum of the $t \in [0, t_1]$ with $h(y(t)) \ge 0$. By continuity $h(y(\tau)) \ge 0$, so $\tau < t_1$, and $h(y(t)) < 0$ for $t \in (\tau, t_1]$. Hence $h(y(\tau)) = 0$. The derivative of $h(y(t))$ at $t = \tau$ is $\nabla h(y(\tau)) \cdot F_1(y(\tau)) > 0$. So $h(y(t)) > 0$ for $t > \tau$ near $\tau$, which is false.

*Step 2: a push into $C$.* For $\varepsilon > 0$ put $F_\varepsilon = F + \varepsilon \nabla h$. Since $h$ is of class $C^2$, the field $\nabla h$ is of class $C^1$ and so locally Lipschitz. Hence $F_\varepsilon$ is locally Lipschitz. At a point with $h = 0$ we have $\nabla h \cdot F_\varepsilon = \nabla h \cdot F + \varepsilon \lvert \nabla h \rvert^2 > 0$, because $\nabla h \ne 0$ there. By step 1, $C$ is positively invariant for $x' = F_\varepsilon(x)$.

*Step 3: a compact tube.* Let $x$ be a solution of $x' = F(x)$ with $x(0) = \xi \in C$, and let $T > 0$ lie in its interval of existence. The set $\Gamma = x([0, T])$ is compact. Each $p \in \Gamma$ has a radius $r_p > 0$ such that the closed ball $\bar B(p, 2 r_p)$ lies in $X$ and $F$ is Lipschitz on it with a constant $L_p$. Finitely many balls $B(p_i, r_{p_i})$ cover $\Gamma$. Let $r$ be the smallest of their radii and $L$ the largest of their constants $L_{p_i}$. Let $\Gamma_r$ be the set of points at distance at most $r$ from $\Gamma$. It is closed and bounded. If $\zeta \in \Gamma_r$, then $|\zeta - \gamma| \le r$ for some $\gamma \in \Gamma$, and $\gamma \in B(p_i, r_{p_i})$ for some $i$. So $\zeta$ and $\gamma$ both lie in $B(p_i, 2 r_{p_i})$. Hence $\Gamma_r$ is a compact subset of $X$, and $|F(\zeta) - F(\gamma)| \le L |\zeta - \gamma|$. Put $M = \max_{\Gamma_r} |\nabla h|$.

*Step 4: the pushed solution stays near $x$.* Fix $\varepsilon > 0$ with $\rho = \varepsilon M T e^{L T} < r$. Let $y$ be the maximal solution of $y' = F_\varepsilon(y)$ with $y(0) = \xi$, on $[0, \omega)$, and put $z(t) = |y(t) - x(t)|$. Let $J$ be the set of $t \in [0, T] \cap [0, \omega)$ with $z \le r$ on $[0, t]$. For $t \in J$ the points $y(s)$ with $s \le t$ lie in $\Gamma_r$, and
$$ \begin{aligned} z(t) &\le \int_0^t \lvert F(y(s)) - F(x(s)) \rvert \, ds + \varepsilon \int_0^t \lvert \nabla h(y(s)) \rvert \, ds \\ &\le \varepsilon M T + \int_0^t L z(s) \, ds . \end{aligned} $$
@lem:fbck-gronwall gives $z(t) \le \rho < r$. So $J$ is an interval that contains $0$, and it is closed in $[0, T] \cap [0, \omega)$. Since $z$ is continuous and $z < r$ on $J$, it is also open there. Hence $J = [0, T] \cap [0, \omega)$. If $\omega \le T$, the solution $y$ stays in the compact set $\Gamma_r$ on $[0, \omega)$, against @thm:exu-blowup. So $\omega > T$, and $z \le \rho$ on $[0, T]$.

*Step 5: the limit.* By step 2, $h(y(t)) \ge 0$ for $t \in [0, T]$. As $\varepsilon \to 0$ we have $\rho \to 0$, so $y(t) \to x(t)$. Since $h$ is continuous, $h(x(t)) \ge 0$. This holds for each $T$, so $x$ stays in $C$.
:::

The necessity part needs neither $\nabla h \ne 0$ nor $C^2$. The sufficiency part needs $\nabla h \ne 0$ in step 2, and the next example shows that this hypothesis cannot be dropped.

::: example ex:lyct-nagumo-fails (A degenerate edge)
On $X = \mathbb{R}$ let $h(x) = -x^2$, so $C = \{ 0 \}$, and let $F(x) = 1$. The only edge point is $0$, and $\nabla h(0) \cdot F(0) = 0 \cdot 1 = 0 \ge 0$. So @eq:lyct-nagumo holds. But the solution $x(t) = t$ leaves $C$ at once. Here $\nabla h(0) = 0$, and in step 2 of the proof the push $\varepsilon \nabla h$ is zero at the edge.
:::

::: example ex:lyct-nagumo-disk (A disk for a damped oscillator)
Let $x_1' = x_2$, $x_2' = -x_1 - x_2$ and $h = 1 - x_1^2 - x_2^2$. Then $\nabla h = (-2 x_1, -2 x_2)$, which is not $0$ on the unit circle, and
$$ \nabla h \cdot F = -2 x_1 x_2 - 2 x_2 (-x_1 - x_2) = 2 x_2^2 \ge 0 . $$
So the closed unit disk is positively invariant. At the points $(\pm 1, 0)$ the field $(0, \mp 1)$ is tangent to the circle, and $\nabla h \cdot F = 0$. So step 1 does not apply by itself, and the push of step 2 is needed.
:::

## Barrier functions

In a control problem we need a condition that holds on an open set, not only on the edge. A function $\alpha \colon \mathbb{R} \to \mathbb{R}$ that is continuous and nondecreasing with $\alpha(0) = 0$ has $\alpha(\sigma) \le 0$ for $\sigma < 0$. That fact is all the next proof uses.

::: proposition prop:lyct-barrier (A barrier condition) {lean="none: no Lean tie is planned"}
Let $X \subseteq \mathbb{R}^n$ be open, let $F \colon X \to \mathbb{R}^n$ be locally Lipschitz, let $h \colon X \to \mathbb{R}$ be of class $C^1$, and put $C = \{ x \in X : h(x) \ge 0 \}$. Let $D \subseteq X$ be open with $C \subseteq D$, and let $\alpha \colon \mathbb{R} \to \mathbb{R}$ be continuous and nondecreasing with $\alpha(0) = 0$. If
$$ \nabla h(x) \cdot F(x) \ge -\alpha(h(x)) \qquad \text{for all } x \in D , $$ {#eq:lyct-barrier}
then $C$ is positively invariant for $x' = F(x)$.
:::

::: proof
Let $x$ be a solution with $x(0) \in C$, and suppose that $h(x(t_1)) < 0$ for some $t_1 > 0$. Put $\eta(t) = h(x(t))$, a $C^1$ function. Let $\tau$ be the supremum of the $t \in [0, t_1]$ with $\eta(t) \ge 0$. Then $\eta(\tau) = 0$, $\tau < t_1$, and $\eta < 0$ on $(\tau, t_1]$. Since $x(\tau) \in C \subseteq D$ and $D$ is open, there is a $t_2 \in (\tau, t_1]$ with $x(t) \in D$ for $t \in [\tau, t_2]$. For these $t$, @eq:lyct-barrier gives $\eta'(t) \ge -\alpha(\eta(t)) \ge 0$, because $\eta(t) \le 0$. By the mean value theorem $\eta(t_2) \ge \eta(\tau) = 0$. This contradicts $\eta(t_2) < 0$.
:::

The proposition asks nothing of $\nabla h$ on the edge. Inside $C$ the condition lets $h$ decrease, but at a rate of at most $\alpha(h)$. For $\alpha(\sigma) = \lambda \sigma$ with $\lambda > 0$ it says $\eta' \ge -\lambda \eta$, so $(e^{\lambda t} \eta)' \ge 0$ and $h(x(t)) \ge e^{-\lambda t} h(x(0))$ while $x$ stays in $D$. The proof never solves the equation $\eta' = -\alpha(\eta)$, so $\alpha$ need not be Lipschitz, and that equation may have many solutions. The open set $D$ cannot be replaced by $C$. In @ex:lyct-nagumo-fails, @eq:lyct-barrier holds on $C = \{ 0 \}$, since $0 \ge -\alpha(0) = 0$, but $C$ is not invariant. On each open $D \ni 0$ the condition fails for each $\alpha$: for small $x > 0$ we would need $-2x \ge -\alpha(-x^2) \ge 0$.

## A safety filter

Now let $X \subseteq \mathbb{R}^n$ be open, and consider the control affine system $x' = f(x) + G(x) u$ of @eq:lyct-affine on $X$, with $f$ and $G$ locally Lipschitz on $X$. For a function $h$ of class $C^2$ we use @eq:lyct-ab with $h$ in place of $V$:
$$ a(x) = \nabla h(x) \cdot f(x) , \qquad b(x) = \nabla h(x)^{\mathsf T} G(x) \in \mathbb{R}^{1 \times m} . $$
Along a solution with the control $u$ we have $\frac{d}{dt} h(x) = a(x) + b(x) u$.

::: definition def:lyct-cbf (Control barrier function) {lean="none: no Lean tie is planned"}
Let $h \colon X \to \mathbb{R}$ be of class $C^2$, let $C = \{ x \in X : h(x) \ge 0 \}$, and let $D \subseteq X$ be open with $C \subseteq D$. Let $\alpha \colon \mathbb{R} \to \mathbb{R}$ be locally Lipschitz and nondecreasing with $\alpha(0) = 0$. The function $h$ is a **control barrier function** on $D$, with $\alpha$, if
$$ a(x) + \alpha(h(x)) > 0 \qquad \text{for each } x \in D \text{ with } b(x) = 0 . $$
:::

Where $b(x) \ne 0$, some control $u$ gives $a(x) + b(x) u + \alpha(h(x)) \ge 0$. So the definition asks that such a control exist at each point of $D$, with a strict inequality where the control has no effect on $h$. Ames, Xu, Grizzle and Tabuada ask only that the supremum over $u$ of $a + bu + \alpha(h)$ be nonnegative on $D$ [@ames2017, Definition 5]. The strict form here makes the law below locally Lipschitz.

::: theorem thm:lyct-safety-filter (The safety filter) {lean="none: no Lean tie is planned"}
Let $h$ be a control barrier function on $D$ with $\alpha$, and let $w \colon X \to \mathbb{R}^m$ be locally Lipschitz. For $x \in D$ put $\psi(x) = a(x) + b(x) w(x) + \alpha(h(x))$ and
$$ k(x) = \begin{cases} w(x) + \max \{ 0, -\psi(x) \} \, b(x)^{\mathsf T} / \lvert b(x) \rvert^2 & b(x) \ne 0 , \\ w(x) & b(x) = 0 . \end{cases} $$ {#eq:lyct-filter}

1. For each $x \in D$ the set $K(x) = \{ u \in \mathbb{R}^m : a(x) + b(x) u + \alpha(h(x)) \ge 0 \}$ is nonempty, closed and convex, and $k(x)$ is its point nearest to $w(x)$.
2. The law $k$ is locally Lipschitz on $D$.
3. The set $C$ is positively invariant for $x' = f(x) + G(x) k(x)$ on $D$.
:::

::: proof
*Part 1.* Fix $x \in D$ and drop it from the notation. If $b \ne 0$, then $K$ is a closed half space. If $b = 0$, then $a + \alpha(h) > 0$ and $K = \mathbb{R}^m$. In both cases $K$ is nonempty, closed and convex, so it has exactly one nearest point to $w$ by part 1 of @thm:cvxs-projection. If $\psi \ge 0$, then $w \in K$ and $k = w$, which is the nearest point. If $\psi < 0$, then $b \ne 0$ and $k = w - \psi b^{\mathsf T} / \lvert b \rvert^2$. Then $a + b k + \alpha(h) = \psi - \psi = 0$, so $k \in K$. For $u \in K$ we have $b u \ge -a - \alpha(h) = b k$, and
$$ \langle w - k , u - k \rangle = \frac{\psi}{\lvert b \rvert^2} \, (b u - b k) \le 0 . $$
By part 2 of @thm:cvxs-projection, $k$ is the nearest point.

*Part 2.* The functions $\nabla h$, $f$, $G$, $w$ and $\alpha \circ h$ are locally Lipschitz, so $a$, $b$ and $\psi$ are locally Lipschitz, since sums and products of locally Lipschitz functions are locally Lipschitz. Let $x_0 \in D$. If $b(x_0) \ne 0$, there is a ball around $x_0$ on which $\lvert b \rvert \ge \lvert b(x_0) \rvert / 2$. On it $1 / \lvert b \rvert^2$ is Lipschitz, and $\max \{ 0, -\psi \}$ is Lipschitz because $s \mapsto \max \{ 0, s \}$ has the constant $1$. So the first line of @eq:lyct-filter is Lipschitz on the ball. If $b(x_0) = 0$, then $\psi(x_0) = a(x_0) + \alpha(h(x_0)) > 0$. By continuity $\psi > 0$ on a ball around $x_0$. There both lines of @eq:lyct-filter give $k = w$, which is Lipschitz near $x_0$.

*Part 3.* The field $F = f + G k$ is locally Lipschitz on $D$ by part 2. By part 1, $\nabla h \cdot F + \alpha(h) = a + b k + \alpha(h) \ge 0$ on $D$. Now @prop:lyct-barrier, applied on the open set $D$, gives the claim.
:::

The law $k$ is called a **safety filter**. It keeps the wanted law $w$ where $w$ is safe enough, and elsewhere it changes $w$ by the least amount. Part 1 says that $k$ solves the quadratic program: minimize $\lvert u - w(x) \rvert^2$ subject to $a(x) + b(x) u + \alpha(h(x)) \ge 0$. The use of such programs for safety, with barrier functions in the constraints, was set out by Ames, Xu, Grizzle and Tabuada in 2017. They show that each locally Lipschitz law with values in $K(x)$ keeps $C$ invariant [@ames2017, Corollary 2], and they give conditions under which the solution of their program is locally Lipschitz [@ames2017, Theorem 3].

::: example ex:lyct-car (A car that keeps its distance)
A car follows another car on a road. Let $d$ be the gap in metres and $v$ the own speed in metres per second, and let the car ahead drive at the constant speed $v_0 = 20$. The control is the acceleration $u$:
$$ d' = v_0 - v , \qquad v' = u . $$
The rule of a time gap of $1.8$ seconds asks for $h = d - 1.8 v \ge 0$. Here $\nabla h = (1, -1.8)$, $a = v_0 - v$ and $b = -1.8 \ne 0$. So $h$ is a control barrier function on $D = X = \mathbb{R}^2$ for each $\alpha$ as in @def:lyct-cbf. Take $\alpha(\sigma) = \lambda \sigma$ with $\lambda > 0$. The set $K(x)$ is $u \le (v_0 - v + \lambda h) / 1.8$, and @eq:lyct-filter gives
$$ k(d, v) = \min \Big\{ w(d, v) , \ \frac{v_0 - v + \lambda h}{1.8} \Big\} . $$
Let the wanted law be the cruise law $w = \frac12 (30 - v)$, and take $\lambda = 1$. Start at $d = 100$ and $v = 30$, so $h = 46$.

*Up to $t = 3.6$.* At $v = 30$ we have $w = 0$, and the bound is $(-10 + 46 - 10 t) / 1.8 \ge 0$ while $t \le 3.6$. So $k = 0$, the speed stays $30$, and $d = 100 - 10 t$. At $t = 3.6$ the gap is $64$ and $h = 10$.

*After $t = 3.6$.* Put $s = t - 3.6$. While $k$ equals the bound, $h' = (v_0 - v) - 1.8 k = -h$, so $h = 10 e^{-s}$. With $\Delta = v - 20$ we get $\Delta' = (-\Delta + 10 e^{-s}) / 1.8$ and $\Delta(0) = 10$, so
$$ \Delta = 22.5 \, e^{-s/1.8} - 12.5 \, e^{-s} , \qquad k = \Delta' = 12.5 \big( e^{-s} - e^{-s/1.8} \big) . $$
These formulas give a solution of the closed loop if $k \le w$ for all $s \ge 0$. With $P = e^{-s/1.8}$ and $Q = e^{-s}$ we have $w - k = 5 + 1.25 P - 6.25 Q$. Since $Q \le 1$ and $Q \le P$, we get $6.25 Q \le 5 + 1.25 P$, so $w - k \ge 0$. The closed loop is locally Lipschitz, so this is the solution.

So $v \to 20$ and $d = h + 1.8 v \to 36$: the car settles at the safe gap behind the car ahead. The braking is strongest where $k' = 0$, that is, at $s = 2.25 \ln 1.8 \approx 1.32$, and there $k = -\frac{50}{9} \cdot 1.8^{-1.25} \approx -2.66$ metres per second squared. Without the filter the cruise law keeps $v = 30$, and the gap $100 - 10 t$ reaches $0$ at $t = 10$.
:::

@fig:lyct-filter shows the solution. The model has no limit on the braking. With a bound $\lvert u \rvert \le u_{\max}$ the set $K(x)$ can contain no allowed control, and @thm:lyct-safety-filter then says nothing.

::: figure fig:lyct-filter {fig=c24-lyct-filter width=0.97}
The car of @ex:lyct-car, from $d = 100$ and $v = 30$. (a) The gap $d$ and the safe gap $1.8 v$ against the time. The gap never falls below the safe gap, and both tend to $36$. (b) The wanted law $w$ (dashed) and the filtered law $k$. They agree up to $t = 3.6$. After that the filter brakes, at most about $2.66$ metres per second squared near $t = 4.92$.
:::

The strict condition where $b = 0$ cannot be dropped. Take the same car and $h = d - 5$, a minimum gap without a time gap. Then $\nabla h = (1, 0)$ and $b = 0$ everywhere: the control does not act on $h$ at once. At $d = 5$ and $v = 25$ we have $a + \alpha(h) = v_0 - v = -5 < 0$, so $K(x)$ is empty for each $\alpha$, and the car hits the minimum gap whatever it does now. This $h$ has a relative degree two. Ames and his coauthors treat that case in [@ames2017, Section III.C]. The term $-1.8 v$ in our $h$ removes the problem.

::: check chk:lyct-safety
1. For $x' = 1 - x$ on $\mathbb{R}$ and $h = 1 - x^2$, check @eq:lyct-nagumo and decide whether $[-1, 1]$ is positively invariant.
2. For the car of @ex:lyct-car with $\lambda = 0.5$, which accelerations $u$ are in $K(x)$ at $d = 50$ and $v = 25$?
3. In @ex:lyct-nagumo-disk compute $\nabla h \cdot F_\varepsilon$ on the unit circle for $F_\varepsilon = F + \varepsilon \nabla h$.
:::
