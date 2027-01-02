---
title: The converse, and small errors of the model
---

The law $u = 2\theta + 2\theta'$ of Section 4.7 holds the rod of @eq:lyct-pendulum upright, because the linear part of the closed loop is a Hurwitz matrix. But the model is not exact: the cart has friction, the rod has a mass that the model ignores, and the motor lags. Does the law still work for a system that differs a little from the model? A Lyapunov function answers the question, and this section shows that one exists whenever the linear part is a Hurwitz matrix.

## Exponential stability

In this section $W \subseteq \mathbb{R}^n$ is open with $0 \in W$, and $f \colon W \to \mathbb{R}^n$ is locally Lipschitz with $f(0) = 0$, with the flow $\varphi_t$.

::: definition def:lyct-exponential (Exponential stability) {lean="none: a definition in words; no Lean tie is planned"}
The origin is **exponentially stable** for $x' = f(x)$ if there are numbers $C \ge 1$, $\mu > 0$ and $r > 0$ such that for each $x$ with $|x| < r$ the solution $\varphi_t(x)$ exists for all $t \ge 0$ and
$$ |\varphi_t(x)| \le C e^{-\mu t} |x| \qquad (t \ge 0) . $$ {#eq:lyct-exponential}
:::

Exponential stability implies asymptotic stability: for $\varepsilon > 0$ take $\delta = \min(r, \varepsilon / C)$. The converse is false. For $x' = -x^3$ the solution is
$$ \varphi_t(x) = \frac{x}{\sqrt{1 + 2 x^2 t}} , $$
since its derivative is $-x^3 (1 + 2x^2 t)^{-3/2} = -\varphi_t(x)^3$. The origin is asymptotically stable, and even globally. But a bound @eq:lyct-exponential with $x \ne 0$ would give $\sqrt{1 + 2x^2 t} \ge e^{\mu t} / C$ for all $t \ge 0$, and the exponential grows faster than the root. So there is no such bound, for any start $x \ne 0$.

## Three equivalent conditions

::: theorem thm:lyct-converse (Converse theorem for exponential stability) {lean="none: no Lean tie is planned"}
Let $f \colon W \to \mathbb{R}^n$ be of class $C^1$ with $f(0) = 0$, and let $A = Df(0)$. The following are equivalent.

1. The origin is exponentially stable for $x' = f(x)$.
2. The matrix $A$ is a Hurwitz matrix.
3. There are an $r > 0$ with $B_r \subseteq W$, a $C^1$ function $V \colon B_r \to \mathbb{R}$ and positive numbers $c_1, c_2, c_3, c_4$ such that for all $x \in B_r$
$$ c_1 |x|^2 \le V(x) \le c_2 |x|^2 , \qquad \nabla V(x) \cdot f(x) \le -c_3 |x|^2 , \qquad |\nabla V(x)| \le c_4 |x| . $$ {#eq:lyct-converse}
:::

The statement that (1) gives a function $V$ is a **converse Lyapunov theorem**. The proof of (1) to (3) builds $V$ from the solutions themselves, and this is the step that extends to other kinds of stability.

::: proof
*(1) implies (3).* Let $C$, $\mu$ and $r_0$ be as in @def:lyct-exponential. Choose $\varrho > 0$ with $\overline{B}_\varrho \subseteq W$, and let $L > 0$ bound the norm of $Df$ on $\overline{B}_\varrho$. The ball is convex, so $|f(x) - f(y)| \le L |x - y|$ there, and $|f(x)| \le L |x|$. Let $r = \min(r_0, \varrho / C)$. For $|x| < r$ the bound gives $|\varphi_t(x)| \le C |x| < \varrho$, so the whole forward orbit lies in $B_\varrho$. Choose $T > 0$ with $C^2 e^{-2\mu T} \le \frac12$, and put
$$ V(x) = \int_0^T |\varphi_t(x)|^2 \, dt \qquad (x \in B_r) . $$ {#eq:lyct-converse-v}
By @thm:dep-differentiable the flow is $C^1$ on an open set that contains $[0, T] \times B_r$, so the integrand is $C^1$ in $(t, x)$. Differentiation under the integral sign over the compact interval $[0, T]$ shows that $V$ is $C^1$, with
$$ \nabla V(x) = 2 \int_0^T D\varphi_t(x)^{\mathsf T} \varphi_t(x) \, dt . $$
We find the four constants.

- Upper bound. $V(x) \le \int_0^\infty C^2 e^{-2\mu t} |x|^2 \, dt = \frac{C^2}{2\mu} |x|^2$, so $c_2 = C^2 / (2\mu)$.
- Lower bound. Along the orbit, $\frac{d}{dt} |\varphi_t(x)|^2 = 2 \varphi_t(x) \cdot f(\varphi_t(x)) \ge -2L |\varphi_t(x)|^2$. So $|\varphi_t(x)|^2 e^{2Lt}$ does not decrease, and $|\varphi_t(x)|^2 \ge e^{-2Lt} |x|^2$. Hence $V(x) \ge c_1 |x|^2$ with $c_1 = (1 - e^{-2LT}) / (2L)$.
- Derivative. By the flow property, $V(\varphi_s(x)) = \int_s^{s+T} |\varphi_t(x)|^2 \, dt$ for $s \ge 0$. The derivative at $s = 0$ is $\nabla V(x) \cdot f(x)$ by the chain rule, and it is $|\varphi_T(x)|^2 - |x|^2$ by the fundamental theorem of calculus. So $\nabla V(x) \cdot f(x) \le (C^2 e^{-2\mu T} - 1) |x|^2 \le -\frac12 |x|^2$, and $c_3 = \frac12$.
- Gradient. The matrix $Y(t) = D\varphi_t(x)$ solves $Y' = Df(\varphi_t(x)) Y$ with $Y(0) = I$, by @thm:dep-differentiable. For a vector $v$, the function $u(t) = |Y(t) v|$ satisfies $u(t) \le |v| + \int_0^t L u(s) \, ds$. So $u(t) \le e^{Lt} |v|$ by @thm:dep-gronwall, and $\lVert Y(t) \rVert \le e^{Lt}$. Hence $|\nabla V(x)| \le \int_0^T 2 e^{Lt} C e^{-\mu t} |x| \, dt \le 2 C T e^{LT} |x|$, and $c_4 = 2 C T e^{LT}$.

*(3) implies (1).* Let $\varrho = r \sqrt{c_1 / c_2}$, let $|x| < \varrho$, and let $v(t) = V(\varphi_t(x))$ while the orbit stays in $B_r$. Then $v' \le -c_3 |\varphi_t(x)|^2 \le -(c_3 / c_2) v$, so $v(t) e^{(c_3/c_2) t}$ does not increase, and
$$ |\varphi_t(x)|^2 \le \frac{v(t)}{c_1} \le \frac{v(0)}{c_1} e^{-(c_3/c_2) t} \le \frac{c_2}{c_1} |x|^2 e^{-(c_3/c_2) t} . $$
In particular $|\varphi_t(x)| \le \sqrt{c_2/c_1} \, |x|$, which is less than $\sqrt{c_2/c_1} \, \varrho = r$. So the orbit cannot reach the sphere $|y| = r$: before a first time $t_1$ on it the bound holds, by continuity it holds at $t_1$, and then $|\varphi_{t_1}(x)| < r$. The orbit stays in a compact ball inside $B_r$, so it exists for all $t \ge 0$ by @thm:exu-blowup. This is @eq:lyct-exponential with $C = \sqrt{c_2 / c_1}$ and $\mu = c_3 / (2 c_2)$.

*(1) implies (2).* By @thm:dep-differentiable, $Y(t) = D\varphi_t(0)$ solves $Y' = Df(\varphi_t(0)) Y = AY$ with $Y(0) = I$, since $\varphi_t(0) = 0$. So $D\varphi_t(0) = e^{tA}$. For a real vector $v$, $e^{tA} v$ is the limit of $\varphi_t(hv) / h$ as $h \to 0$, so $|e^{tA} v| \le C e^{-\mu t} |v|$. For a complex vector $w = a + ib$ with real $a$ and $b$, we get $|e^{tA} w| \le C e^{-\mu t} (|a| + |b|) \le \sqrt 2 \, C e^{-\mu t} |w|$. Let $\lambda$ be an eigenvalue of $A$, with an eigenvector $w \ne 0$. Then $e^{tA} w = e^{\lambda t} w$, so $e^{t \operatorname{Re} \lambda} \le \sqrt 2 \, C e^{-\mu t}$ for all $t \ge 0$. Hence $\operatorname{Re} \lambda \le -\mu < 0$. The argument also excludes eigenvalues on the imaginary axis, where the linear part by itself does not decide asymptotic stability.

*(2) implies (3).* By @thm:lyap-equation there is a symmetric positive definite $P$ with $A^{\mathsf T} P + PA = -I$. Let $V(x) = x^{\mathsf T} P x$, so $c_1$ and $c_2$ are the least and the largest eigenvalue of $P$, and $\nabla V(x) = 2Px$ gives $c_4 = 2 \lVert P \rVert$. Write $f(x) = Ax + \rho(x)$. Since $f$ is differentiable at $0$, there is an $r > 0$ with $B_r \subseteq W$ and $|\rho(x)| \le |x| / (4 \lVert P \rVert)$ on $B_r$. There
$$ \nabla V(x) \cdot f(x) = x^{\mathsf T} (A^{\mathsf T} P + PA) x + 2 x^{\mathsf T} P \rho(x) \le -|x|^2 + \tfrac12 |x|^2 , $$
so $c_3 = \frac12$.
:::

::: example ex:lyct-converse-pendulum
For the rod with the law $u = 2\theta + 2\theta'$, the closed loop has the linear part
$$ A = \begin{bmatrix} 0 & 1 \\ -1 & -2 \end{bmatrix} . $$
Write $P$ with the rows $(p, q)$ and $(q, s)$. The equation $A^{\mathsf T} P + PA = -I$ gives $-2q = -1$, $p - 2q - s = 0$ and $2q - 4s = -1$. So $q = s = \frac12$ and $p = \frac32$. The eigenvalues of $P$ are $1 \pm \frac{\sqrt 2}{2}$, so near $0$ the proof gives $c_1 = 1 - \frac{\sqrt 2}{2} \approx 0.293$, $c_2 = 1 + \frac{\sqrt 2}{2} \approx 1.707$, $c_3 = \frac12$ and $c_4 = 2 + \sqrt 2 \approx 3.414$. The rate in (1) is $\mu = c_3 / (2c_2) \approx 0.146$, with $C = \sqrt{c_2 / c_1} = 1 + \sqrt 2$.
:::

## Small errors of the model

Let the true system be $x' = f(x) + g(t, x)$, where $g$ is the error of the model. The function $V$ of the model also serves for the true system, as long as $g$ is small against the margin in @eq:lyct-converse.

::: proposition prop:lyct-robust (Exponential stability survives small errors) {lean="none: no Lean tie is planned"}
Let $f$, $V$, $r$ and $c_1, \dots, c_4$ be as in part (3) of @thm:lyct-converse. Let $g \colon [0, \infty) \times B_r \to \mathbb{R}^n$ be continuous, with a derivative $D_x g$ that is continuous in $(t, x)$.

1. If $|g(t, x)| \le \gamma |x|$ on $[0, \infty) \times B_r$ with $\gamma < c_3 / c_4$, then the origin is exponentially stable for $x' = f(x) + g(t, x)$, uniformly in the start time: for $t_0 \ge 0$ and $|x(t_0)| < r \sqrt{c_1/c_2}$,
$$ |x(t)| \le \sqrt{c_2/c_1} \, e^{-\mu (t - t_0)} |x(t_0)| \quad (t \ge t_0) , \qquad \mu = \frac{c_3 - \gamma c_4}{2 c_2} . $$
2. If $|g(t, x)| \le \delta$ on $[0, \infty) \times B_r$ with $\delta < (c_3 / c_4) \, r \sqrt{c_1 / c_2}$, then each solution with $|x(0)| < r \sqrt{c_1/c_2}$ exists for all $t \ge 0$, stays in $B_r$, and
$$ \limsup_{t \to \infty} |x(t)| \le \frac{c_4}{c_3} \sqrt{\frac{c_2}{c_1}} \, \delta . $$ {#eq:lyct-ultimate}
:::

::: proof
Put $g(t, x) = g(0, x)$ for $t < 0$. Then $f + g$ is continuous and locally Lipschitz in $x$ on the open set $\mathbb{R} \times B_r$, so solutions exist and are unique by @thm:exu-maximal. Along a solution in $B_r$, let $v(t) = V(x(t))$. Then
$$ v' = \nabla V(x) \cdot f(x) + \nabla V(x) \cdot g(t, x) \le -c_3 |x|^2 + c_4 |x| \, |g(t, x)| . $$ {#eq:lyct-robust-rate}

Part 1. By @eq:lyct-robust-rate, $v' \le -(c_3 - \gamma c_4) |x|^2$, with $c_3 - \gamma c_4 > 0$. The proof of (3) implies (1) in @thm:lyct-converse, with $c_3$ replaced by $c_3 - \gamma c_4$ and the time $0$ replaced by $t_0$, gives the claim. That proof used only the inequality for $v'$, not the form of the field.

Part 2. For $\delta = 0$ part 1 applies with $\gamma = 0$, so let $\delta > 0$. Fix $\vartheta \in (0, 1)$ with $\delta < \vartheta (c_3 / c_4) r \sqrt{c_1 / c_2}$, and put $R = c_4 \delta / (\vartheta c_3)$, so $R \sqrt{c_2/c_1} < r$. For $|x| \ge R$ we have $c_4 \delta |x| \le \vartheta c_3 |x|^2$, so @eq:lyct-robust-rate gives
$$ v' \le -(1 - \vartheta) c_3 |x|^2 \qquad \text{whenever } |x(t)| \ge R . $$ {#eq:lyct-robust-outside}
Let $\ell = c_2 R^2$. A point with $V(x) \ge \ell$ has $c_2 |x|^2 \ge V(x) \ge \ell$, so $|x| \ge R$.

*A trap.* Let $\ell \le a < c_1 r^2$, and let $K_a = \{ x \in B_r : V(x) \le a \}$. Since $|x|^2 \le V(x)/c_1 \le a / c_1 < r^2$ on it, $K_a$ is a compact subset of $B_r$. Let a solution satisfy $x(t_1) \in K_a$, and let $s_*$ be the supremum of the times $s \ge t_1$ in its maximal interval with $x(\sigma) \in K_a$ for all $\sigma \in [t_1, s]$. Suppose that $s_*$ is less than the right end of the interval. Then $x(s_*) \in K_a$, since $K_a$ is closed. If $V(x(s_*)) < a$, then by continuity $x(\sigma) \in K_a$ for $\sigma$ near $s_*$, against the choice of $s_*$. So $V(x(s_*)) = a \ge \ell$, hence $|x(s_*)| \ge R$, and $v'(s_*) < 0$ by @eq:lyct-robust-outside. So $v < a$ on an interval after $s_*$, where $x$ also stays in the open ball $B_r$. Again $x(\sigma) \in K_a$ there, against the choice of $s_*$. So the solution stays in the compact set $K_a$ for $t \ge t_1$, and it exists for all such $t$ by @thm:exu-blowup.

*The bound.* Let $|x(0)| < r \sqrt{c_1/c_2}$, so $V(x(0)) < c_1 r^2$. Take $a = \max(V(x(0)), \ell)$. The solution stays in $K_a$, so it exists for all $t \ge 0$ and stays in $B_r$. While $v(t) \ge \ell$, @eq:lyct-robust-outside and $|x|^2 \ge v/c_2$ give $v' \le -(1 - \vartheta)(c_3/c_2) \ell$. So $v$ reaches $\ell$ at some time $t_*$, and the trap with $a = \ell$ keeps $v(t) \le \ell$ for $t \ge t_*$. Then
$$ |x(t)| \le \sqrt{\ell / c_1} = \sqrt{c_2/c_1} \, R = \frac{c_4}{\vartheta c_3} \sqrt{\frac{c_2}{c_1}} \, \delta \qquad (t \ge t_*) . $$
The start condition does not depend on $\vartheta$, and each $\vartheta < 1$ close to $1$ is allowed. Letting $\vartheta \to 1$ gives @eq:lyct-ultimate.
:::

For the rod of @ex:lyct-converse-pendulum, $c_3 / c_4 = 1/(4 + 2\sqrt 2) \approx 0.146$. So each error of the model with $|g(t, x)| \le 0.14 |x|$ near the upright position keeps the law $u = 2\theta + 2\theta'$ working, with an exponential rate. An error that does not vanish at $0$, such as a constant push of size $\delta$, leaves the rod within about $(c_4/c_3) \sqrt{c_2/c_1} \, \delta = (8 + 6\sqrt 2) \delta \approx 16.5 \, \delta$ of the top in the long run. The constants of a quadratic $V$ are often far from sharp; the proposition gives a guarantee, not an estimate.

## When the linear part is zero

For $x' = -x^3$ the derivative at $0$ is $0$, not a Hurwitz matrix, and the origin is not exponentially stable. So part 1 of @prop:lyct-robust cannot hold for any function $V$. Indeed it fails in the strongest way. Let $\gamma > 0$ and $g(t, x) = \gamma x$, so $|g| \le \gamma |x|$. The perturbed system $x' = -x^3 + \gamma x$ has the equilibria $\pm \sqrt\gamma$, which come as near to $0$ as we like for small $\gamma$. For $0 < x < \sqrt\gamma$ we have $x' > 0$, so solutions move away from $0$, and the origin is not even stable. An asymptotically stable equilibrium without exponential decay can be destroyed by an error as small as we like.

## The converse for asymptotic stability

The converse holds for asymptotic stability too, but the proof is harder, since $\int_0^T |\varphi_t(x)|^2 \, dt$ need not have the right properties. Massera proved in 1956 that a locally Lipschitz field with an asymptotically stable equilibrium has a smooth Lyapunov function $V$ with $\dot V < 0$ off the equilibrium near it. When the stability is global, $V$ can be radially unbounded on $\mathbb{R}^n$. Kurzweil extended the result to fields that are only continuous. We state these results without proof, as Sontag reports them in the notes to his Chapter 5 [@sontag1998, Section 5.10]. Section 5.5 uses them only as a reason to look for a function $V$.

::: check chk:lyct-converse
1. For $x' = -x$ on $\mathbb{R}$, compute $V(x) = \int_0^T \varphi_t(x)^2 \, dt$ and the constants $c_1, \dots, c_4$ of @eq:lyct-converse.
2. Check that $P$ with the rows $(\frac32, \frac12)$ and $(\frac12, \frac12)$ solves $A^{\mathsf T} P + PA = -I$ for the matrix $A$ of @ex:lyct-converse-pendulum.
3. Explain without computation why $x' = -x^3$ has no $C^1$ function $V$ with the properties of part (3) of @thm:lyct-converse on any ball.
:::
