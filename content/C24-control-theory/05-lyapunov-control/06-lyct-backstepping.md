---
title: Backstepping, damping and the swing-up
---

Take $x' = x^2 + \xi$, $\xi' = u$ on $\mathbb{R}^2$. If $\xi$ were the control, the choice $\xi = -x^2 - x$ would give $x' = -x$. But $\xi$ is a state, and the control moves only its rate. So we treat $\xi$ as a control for one step, and then we steer the error $\xi - (-x^2 - x)$ to $0$. This section turns the idea into a theorem. Then it treats laws that only add friction, and it proves that the energy law of Section 5.1 swings the rod up.

## Backstepping

::: theorem thm:lyct-backstepping (Backstepping) {lean="none: no Lean tie is planned"}
Let $f, g \colon \mathbb{R}^n \to \mathbb{R}^n$ be of class $C^1$ with $f(0) = 0$, and consider
$$ x' = f(x) + g(x) \xi , \qquad \xi' = u , \qquad (x, \xi) \in \mathbb{R}^n \times \mathbb{R} , \ u \in \mathbb{R} . $$ {#eq:lyct-strict}
Let $\alpha \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$ with $\alpha(0) = 0$. Let $V \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$ and radially unbounded, with $V(0) = 0$, $V(x) > 0$ for $x \ne 0$ and
$$ \nabla V(x) \cdot \big( f(x) + g(x) \alpha(x) \big) < 0 \qquad (x \ne 0) . $$ {#eq:lyct-virtual}
Let $c > 0$. Then the law
$$ u = \nabla \alpha(x) \cdot \big( f(x) + g(x) \xi \big) - \nabla V(x) \cdot g(x) - c \big( \xi - \alpha(x) \big) $$ {#eq:lyct-backstep-law}
is of class $C^1$ on $\mathbb{R}^{n+1}$, and the origin is globally asymptotically stable for the closed loop. The function $W(x, \xi) = V(x) + \frac12 (\xi - \alpha(x))^2$ has
$$ \dot W = \nabla V(x) \cdot \big( f(x) + g(x) \alpha(x) \big) - c \big( \xi - \alpha(x) \big)^2 . $$ {#eq:lyct-backstep-decrease}
:::

::: proof
The functions $\nabla \alpha$ and $\nabla V$ are $C^1$, and $f$ and $g$ are $C^1$. So the law is $C^1$, and the closed-loop field is $C^1$, hence locally Lipschitz. Put $z = \xi - \alpha(x)$. Along a solution of the closed loop,
$$ x' = f + g \alpha + g z , \qquad z' = u - \nabla \alpha \cdot x' = u - \nabla \alpha \cdot (f + g \xi) = -\nabla V \cdot g - c z . $$
The function $W$ is $C^2$, and by the chain rule
$$ \dot W = \nabla V \cdot (f + g \alpha) + (\nabla V \cdot g) z + z (-\nabla V \cdot g - c z) = \nabla V \cdot (f + g \alpha) - c z^2 . $$
This is @eq:lyct-backstep-decrease. We check the hypotheses of part 1 of @thm:lyct-global for $W$.

- $W(0, 0) = V(0) + \frac12 \alpha(0)^2 = 0$. If $W(x, \xi) = 0$, then $V(x) = 0$ and $\xi = \alpha(x)$, so $x = 0$ and $\xi = \alpha(0) = 0$. So $W > 0$ off the origin.
- $W$ is radially unbounded. Suppose not. Then there are a $C$ and points $(x_j, \xi_j)$ with $|(x_j, \xi_j)| \to \infty$ and $W(x_j, \xi_j) \le C$. Since $V(x_j) \le C$ and $V$ is radially unbounded, the $x_j$ lie in a bounded set. So the numbers $\alpha(x_j)$ are bounded, and $(\xi_j - \alpha(x_j))^2 \le 2C$. So the $\xi_j$ are bounded too, a contradiction.
- $\dot W < 0$ off the origin. If $x \ne 0$, the first term of @eq:lyct-backstep-decrease is negative and the second is $\le 0$. If $x = 0$ and $\xi \ne 0$, the first term is $0$ and the second is $-c \xi^2 < 0$, since $\alpha(0) = 0$.

So the origin is globally asymptotically stable.
:::

The law $\alpha$ for the virtual control $\xi$ is passed back through one integrator, and this gives the name **backstepping**. The new function $W$ is a [[control-lyapunov-function|control Lyapunov function]] for @eq:lyct-strict in the sense of @def:lyct-clf. Here $\partial W / \partial \xi = \xi - \alpha(x)$ plays the part of $b$, and where it vanishes, $\dot W = \nabla V \cdot (f + g \alpha) < 0$ for $x \ne 0$. So Sontag's formula of Section 5.5 also applies to $W$. If $f$, $g$, $\alpha$ and $V$ are $C^\infty$, then the law and $W$ are $C^\infty$, and the pair can serve as $(\alpha, V)$ for one more integrator. A chain $x' = f(x) + g(x) \xi_1$, $\xi_1' = \xi_2$, ..., $\xi_r' = u$ is treated in $r$ steps. Each step uses one more derivative of the data.

::: example ex:lyct-backstep (A square that pushes outward)
Take $x' = x^2 + \xi$, $\xi' = u$, so $f(x) = x^2$ and $g(x) = 1$. Let $V = \frac12 x^2$ and $\alpha(x) = -x^2 - x$. Then
$$ \nabla V \cdot (f + g \alpha) = x (x^2 - x^2 - x) = -x^2 < 0 \qquad (x \ne 0) . $$
With $\nabla \alpha = -2x - 1$ and $c = 1$, the law @eq:lyct-backstep-law is
$$ u = -(2x + 1)(x^2 + \xi) - x - (\xi + x^2 + x) = -2x^3 - 2x^2 - 2x \xi - 2x - 2\xi . $$
The function $W = \frac12 x^2 + \frac12 (\xi + x^2 + x)^2$ has $\dot W = -x^2 - (\xi + x^2 + x)^2$. The linear part of the closed loop is $x' = \xi$, $\xi' = -2x - 2\xi$, with the eigenvalues $-1 \pm i$. The law keeps the terms $-2x^3$ and $-2x\xi$, which a design that uses only the linear part would drop.
:::

## Damping

When the drift does not increase $V$, a law can add friction in the directions that the control reaches. For @eq:lyct-affine and a $C^1$ function $V$ we use $a$ and $b$ of @eq:lyct-ab.

::: proposition prop:lyct-damping (Damping) {lean="none: no Lean tie is planned"}
For @eq:lyct-affine, let $V \colon \mathbb{R}^n \to \mathbb{R}$ be of class $C^2$ and radially unbounded, with $V(0) = 0$, $V(x) > 0$ for $x \ne 0$ and $a(x) = \nabla V(x) \cdot f(x) \le 0$ for all $x$. Let $x \equiv 0$ be the only solution $x \colon \mathbb{R} \to \mathbb{R}^n$ of $x' = f(x)$ with $a(x(t)) = 0$ and $b(x(t)) = 0$ for all $t$. Then the law $u = -b(x)^{\mathsf T}$ is of class $C^1$, and the origin is globally asymptotically stable for the closed loop.
:::

::: proof
The function $b = \nabla V^{\mathsf T} G$ is $C^1$, since $V$ is $C^2$ and $G$ is $C^1$. So the closed-loop field $F = f - G b^{\mathsf T}$ is $C^1$, and $F(0) = 0$. Along it, $\dot V = a + b u = a - |b|^2 \le 0$. We use part 2 of @thm:lyct-global. Let $x \colon \mathbb{R} \to \mathbb{R}^n$ solve $x' = F(x)$ with $\dot V(x(t)) = 0$ for all $t$. Then $a(x(t)) = |b(x(t))|^2$, and $a \le 0$, so $a(x(t)) = 0$ and $b(x(t)) = 0$. The control $u = -b(x(t))^{\mathsf T}$ vanishes, so $x$ solves $x' = f(x)$ on $\mathbb{R}$, with $a = 0$ and $b = 0$ along it. By the hypothesis $x \equiv 0$.
:::

For the oscillator $x_1' = x_2$, $x_2' = -x_1 + u$ with $V = \frac12 |x|^2$ we get $a = 0$ and $b = x_2$, so the law is $u = -x_2$, a friction. A solution of the free oscillator with $x_2 \equiv 0$ has $x_1 = x_2' = 0$. So the origin is globally asymptotically stable.

The hypothesis on solutions of $x' = f(x)$ can fail. Take two oscillators on $\mathbb{R}^4$, with the control on the second one only:
$$ x_1' = x_2 , \quad x_2' = -x_1 , \quad x_3' = x_4 , \quad x_4' = -x_3 + u . $$
With $V = \frac12 |x|^2$ we have $a = 0$ and $b = x_4$. The solution $(\cos t, -\sin t, 0, 0)$ of the free system has $a = 0$ and $b = 0$ for all $t$, and it is also a solution of the closed loop with $u = -x_4$. It does not tend to $0$. In this case no law helps: the first oscillator does not feel the control.

## The swing-up

We return to the rod of Section 5.1. The law @eq:lyct-swing-law in @eq:lyct-pendulum gives the closed loop
$$ \theta'' = \sin \theta - k E \theta' \cos^2 \theta , \qquad E = \tfrac12 \theta'^2 + \cos \theta - 1 . $$ {#eq:lyct-swing-loop}
With $\omega = \theta'$ this is a system on $\mathbb{R}^2$ whose field is $C^1$. The angle counts turns: $\theta$ and $\theta + 2\pi$ give the same position of the rod.

::: theorem thm:lyct-swing-up (Swing-up by energy) {lean="none: no Lean tie is planned"}
Let $k > 0$, and let $\theta$ solve @eq:lyct-swing-loop with a start that is not a rest at the bottom: $(\theta(0), \theta'(0))$ is not of the form $(\pi + 2\pi j, 0)$ with an integer $j$.

1. The solution exists for all $t \ge 0$. Its energy satisfies $E' = -k E (\theta' \cos \theta)^2$. For all $t$ the number $E(t)$ has the sign of $E(0)$, or it is $0$ if $E(0) = 0$, and $|E|$ does not increase.
2. $E(t) \to 0$ as $t \to \infty$.
3. The solution comes as near to the rest at the top as we want: there are times $t_i \to \infty$ with $\cos \theta(t_i) \to 1$, $\sin \theta(t_i) \to 0$ and $\theta'(t_i) \to 0$.
4. If $E(0) \le 0$, then the control $u = k E \theta' \cos \theta$ has $|u(t)| \le (4/3)^{3/2} k < 1.54 k$ for all $t \ge 0$.
:::

The set $E = 0$ consists of the rest at the top and two orbits that leave it and come back to it. The proof shows only that the solution comes near this set. So part 3 says "comes near", not "converges", and it does not say that the rest at the top is stable for this law. For $E > 0$ the rod can turn over, so $\theta$ can grow without bound. The proof therefore uses the point $(\cos \theta, \sin \theta, \theta')$ of $\mathbb{R}^3$, which stays in a compact set.

The proof has four steps. The energy satisfies a linear equation, so its sign is fixed and $|E|$ does not increase. On the cylinder of the points $(\cos \theta, \sin \theta, \theta')$ the field is $C^1$, and the set of limit points is compact and invariant, with $E = 0$ on it. On the set $E = 0$ the control vanishes, and each free motion there tends to the rest at the top. Part 4 finds the largest value of a bound for $k |E| |\theta'|$ that depends only on $E$, for $-2 \le E \le 0$.

::: proof
*Part 1.* With $\omega = \theta'$, @eq:lyct-energy-rate with $u = k E \omega \cos \theta$ gives $E' = -k p(t) E$, where $p = (\omega \cos \theta)^2$ is continuous. So $E(t) = E(0) \exp(-k \int_0^t p)$ on the interval of existence. Hence $E$ has a constant sign and $|E|$ does not increase. Then $\frac12 \omega^2 = E + 1 - \cos \theta \le |E(0)| + 2$, so $\omega$ is bounded, by $M$ say, and $|\theta(t)| \le |\theta(0)| + M t$. On each bounded time interval the solution stays in a compact set, so it exists for all $t \ge 0$ by @thm:exu-blowup.

*The cylinder.* On $\mathbb{R}^3$ with the points $z = (c, s, \omega)$ put $e(z) = \frac12 \omega^2 + c - 1$ and
$$ c' = -s \omega , \qquad s' = c \omega , \qquad \omega' = s - k \, e(z) \, \omega c^2 . $$ {#eq:lyct-swing-cylinder}
The field is a polynomial, so it is $C^1$, and we write $\varphi_t$ for its flow. If $\theta$ solves @eq:lyct-swing-loop, then $z = (\cos \theta, \sin \theta, \theta')$ solves @eq:lyct-swing-cylinder. The derivative of $c^2 + s^2$ is $0$, so the set $S = \{ c^2 + s^2 = 1 \}$ is invariant. Each point of $S$ is $(\cos \theta_0, \sin \theta_0, \omega_0)$ for some $\theta_0$. So by uniqueness each solution in $S$ comes from a solution of @eq:lyct-swing-loop. Along @eq:lyct-swing-cylinder on all of $\mathbb{R}^3$,
$$ \dot e = \omega (s - k e \omega c^2) - s \omega = -k e \, \omega^2 c^2 . $$

*Part 2.* Let $z(t)$ be the image of our solution, and $e_0 = e(z(0))$. On $S$ we have $e = -2$ only at the rest at the bottom, $(-1, 0, 0)$, so $e_0 > -2$. By part 1, $e(z(t)) \ge m = \min(e_0, 0) > -2$ for all $t \ge 0$. The set $\Omega = \{ z \in S : e(z)^2 \le e_0^2 \}$ is closed, and it is bounded, since $|c|, |s| \le 1$ and $\frac12 \omega^2 \le |e_0| + 2$ on it. It is positively invariant by part 1. Let $L$ be the set of limit points of $z(t)$. By @lem:lyap-limit-set, $L$ is nonempty, compact and invariant, and $L \subseteq \Omega$. The function $e(z(t))^2$ does not increase, so it has a limit $\ell \ge 0$, and $e^2 = \ell$ on $L$ by continuity. Let $q \in L$ and $y(t) = \varphi_t(q)$, which lies in $L$ for all $t \in \mathbb{R}$. Then $e(y(t))^2 = \ell$ is constant.

Suppose that $\ell > 0$. Then $e(y(t)) \ne 0$, and $\dot e = 0$ gives $\omega c = 0$ along $y$ for all $t$. The set $J = \{ t : \omega(t) \ne 0 \}$ is open. On $J$ we have $c = 0$, so $s^2 = 1$ and $0 = c' = -s \omega \ne 0$. So $J$ is empty, and $\omega \equiv 0$. Then $0 = \omega' = s$, so $y(t)$ is $(1, 0, 0)$ or $(-1, 0, 0)$. The first has $e = 0$, and the second has $e = -2 < m$, which no limit point can have. This is a contradiction, so $\ell = 0$ and $E(t) \to 0$.

*Part 3.* Now $e = 0$ on $L$. Let $q \in L$. If $q = (1, 0, 0)$, part 3 holds. Otherwise $y(t) = \varphi_t(q)$ lies in $L$, so $e = 0$ along $y$, and the control term vanishes: $y$ comes from a solution $\vartheta$ of the free rod $\vartheta'' = \sin \vartheta$ with $\frac12 \vartheta'^2 = 1 - \cos \vartheta = 2 \sin^2(\vartheta / 2)$. The point $(1, 0, 0)$ is an equilibrium, so by uniqueness $y(t) \ne (1, 0, 0)$ for all $t$. Hence $\vartheta' \ne 0$ for all $t$, since $\vartheta' = 0$ and $e = 0$ give $\cos \vartheta = 1$. So $\vartheta'$ has a constant sign. Let it be positive, and shift $\vartheta$ by a multiple of $2\pi$ so that $\vartheta(0) \in (0, 2\pi)$. Then $\vartheta' = 2 |\sin(\vartheta / 2)|$, a scalar equation with a locally Lipschitz right side and the equilibria $2\pi j$. By uniqueness $\vartheta(t)$ stays in $(0, 2\pi)$, and it increases. So it has a limit $\vartheta_* \in (0, 2\pi]$ as $t \to \infty$. If $\vartheta_* < 2\pi$, then $\vartheta(t)$ lies in the compact interval $[\vartheta(0), \vartheta_*]$ inside $(0, 2\pi)$, where $2 \sin(\vartheta / 2)$ has a positive minimum $\mu$. Then $\vartheta' \ge \mu$ for all $t \ge 0$, and $\vartheta \to \infty$, which is false. So $\vartheta \to 2\pi$, $\vartheta' \to 0$ and $y(t) \to (1, 0, 0)$. If the sign is negative, the same argument gives $\vartheta \to 0$. The set $L$ is closed and contains $y(t)$ for all $t$, so $(1, 0, 0) \in L$. This is part 3.

*Part 4.* Let $E(0) \le 0$. By part 1, $-2 \le E(t) \le 0$ for all $t$. Put $r = -E \in [0, 2]$. Then $\frac12 \theta'^2 = E + 1 - \cos \theta \le 2 - r$, so
$$ |u| \le k \, |E| \, |\theta'| \le k \, r \sqrt{2(2 - r)} . $$
The function $h(r) = 2 r^2 (2 - r)$ has $h'(r) = 2r(4 - 3r)$, so on $[0, 2]$ its largest value is $h(4/3) = 64/27$. Hence $|u| \le k \sqrt{64/27} = (4/3)^{3/2} k = 1.5396 k$.
:::

::: example ex:lyct-swing-weak (The weak motor)
Take $k = 0.12$. By part 4, from each start with $E(0) \le 0$ the swing-up law asks for at most $1.5396 \cdot 0.12 = 0.1848$, which the motor of Section 5.1 can give. Near the top we switch to the law $u = 2\theta + 2\theta'$ of Section 4.7, with the angle taken in $(-\pi, \pi]$. The state $x = (\theta, \theta')$ then has the linear part $x' = A_K x$ with $A_K = \begin{bmatrix} 0 & 1 \\ -1 & -2 \end{bmatrix}$. The matrix $P = \begin{bmatrix} 3/2 & 1/2 \\ 1/2 & 1/2 \end{bmatrix}$ solves $A_K^{\mathsf T} P + P A_K = -I$, and $P^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 3 \end{bmatrix}$. Let $Q = \{ x : x^{\mathsf T} P x \le 0.005 \}$.

*In $Q$ the motor suffices.* For $l = (2, 2)$ the Cauchy-Schwarz inequality for the inner product of $P$ gives $|l \cdot x|^2 \le (l^{\mathsf T} P^{-1} l)(x^{\mathsf T} P x)$. Here $l^{\mathsf T} P^{-1} l = 8$, so $|u| \le \sqrt{8 \cdot 0.005} = 0.2$ in $Q$. In the same way $|\theta| \le \sqrt{0.005} = 0.0707$ in $Q$.

*$Q$ is positively invariant for the true rod.* With this law, $\theta'' = -\theta - 2\theta' + g$, where $g = (\sin \theta - \theta) + u (1 - \cos \theta)$. Since $|\sin \theta - \theta| \le |\theta|^3 / 6$ and $|1 - \cos \theta| \le \theta^2 / 2$, in $Q$
$$ |g| \le \theta^2 \Big( \frac{0.0707}{6} + \frac{0.2}{2} \Big) \le 0.1118 \cdot 0.0707 \, |\theta| \le 0.0080 \, |x| . $$
For $V = x^{\mathsf T} P x$ this gives $\dot V = -|x|^2 + g (\theta + \theta') \le -|x|^2 + 0.0080 \sqrt 2 \, |x|^2 \le -0.98 |x|^2$. So $V$ decreases in $Q$, the set $Q$ is positively invariant, and $\dot V \le -0.98 |x|^2 \le -0.57 V$, since the largest eigenvalue of $P$ is $1 + \sqrt 2 / 2 = 1.7071$. Hence $V(t) \le V(0) e^{-0.57 t}$, and the rod tends to the rest at the top.

*Together.* By part 3 of @thm:lyct-swing-up the swing-up solution enters the interior of $Q$, with its angle taken in $(-\pi, \pi]$. So the law "swing up until the state enters $Q$, then use $u = 2\theta + 2\theta'$" brings the rod from each start with $-2 < E(0) \le 0$ to rest at the top. At all times $|u| \le 0.2$. This law switches, so it is not continuous.

*What a computation adds.* Runge-Kutta steps of size $0.001$ from rest at $\theta = 3$, where $E = \cos 3 - 1 = -1.990$, give these numbers. The energy increases at each step. It passes $-1$ at $t \approx 25$ and $-0.1$ at $t \approx 57$, and the state enters $Q$ at $t \approx 138$, at $(\theta, \theta') \approx (-0.069, 0.048)$. The largest control on the way is $0.1846$. @fig:lyct-swing-up shows this solution. The computation gives a time, and the theorem gives none. But the numbers come from finite steps and are not a proof. The proof above is what shows that the state enters $Q$ from every such start.

A start at rest at the bottom stays there, since then $u = 0$ and the rod does not move. A small push first is needed.
:::

::: check chk:lyct-backstepping
1. For $x' = x + \xi$, $\xi' = u$ take $V = \frac12 x^2$, $\alpha(x) = -2x$ and $c = 1$. Compute the law @eq:lyct-backstep-law and the linear part of the closed loop.
2. In @prop:lyct-damping, why does $\dot V = 0$ along a solution force $u = 0$?
3. Compute $E$ for the state $(\theta, \theta') = (\pi / 2, 1)$. Does the swing-up law push the energy up or down there, and what is $u$ for $k = 0.12$?
:::
