---
title: Evolution equations and gradient flows
---

Let $f(x) = \lvert x \rvert$ on $\mathbb{R}$, and start at $x = 1$. The gradient flow should satisfy $u' = -1$ while $u > 0$, and then stay at $0$, where $0 \in \partial f(0)$. So $u(t) = \max(1 - t, 0)$, and the flow stops in finite time. The equation is $-u'(t) \in \partial f(u(t))$, with a set on the right. This section solves $-u' \in A u$ for every maximally monotone $A$. The method is to replace $A$ by $A_\lambda$ and let $\lambda \downarrow 0$.

## Curves in a Hilbert space

Let $v \colon [a, b] \to H$ be continuous. The map $e \mapsto \int_a^b \langle v(t), e \rangle \, dt$ is linear, with bound $(b - a) \max_t \lVert v(t) \rVert \, \lVert e \rVert$. By @thm:hilb-riesz-frechet there is exactly one $w \in H$ with $\langle w, e \rangle = \int_a^b \langle v(t), e \rangle \, dt$ for all $e$, and we write $w = \int_a^b v$. With $e = w/\lVert w \rVert$ we get $\lVert \int_a^b v \rVert \le \int_a^b \lVert v \rVert$. If $U(t) = x + \int_0^t v$, then
$$ \Bigl\lVert \frac{U(t + s) - U(t)}{s} - v(t) \Bigr\rVert \le \frac{1}{\lvert s \rvert} \Bigl\lvert \int_t^{t + s} \lVert v(r) - v(t) \rVert \, dr \Bigr\rvert \to 0 , $$
so $U$ is differentiable with $U' = v$. Conversely, a $C^1$ curve $U$ satisfies $U(t) - U(0) = \int_0^t U'$, by the real fundamental theorem of calculus applied to $\langle U(t), e \rangle$. For $C^1$ curves $w$, the product rule gives $\frac{d}{dt} \lVert w \rVert^2 = 2 \langle w', w \rangle$.

::: lemma lem:mxmn-lipschitz-curve (Lipschitz curves) {lean="none: Mathlib has no a.e. differentiability of Lipschitz curves in a Hilbert space"}
Let $u \colon [0, T] \to H$ be $M$-Lipschitz. Then $u$ is differentiable at almost every $t \in [0, T]$, and $\lVert u'(t) \rVert \le M$ there.
:::

::: proof
The image $u([0, T])$ is compact, so it is separable by @prop:cpt-separable. Its closed linear span $H_0$ is a separable Hilbert space, and @thm:hilb-separable gives a countable complete orthonormal system $(e_k)$ in $H_0$. If it is finite, the claim follows from the real case below, so let it be infinite. Each $u_k(t) = \langle u(t), e_k \rangle$ is $M$-Lipschitz, hence absolutely continuous. By @thm:ldiff-ftc, $u_k$ is differentiable almost everywhere, $u_k' \in L^1$, $\lvert u_k' \rvert \le M$, and $u_k(t) - u_k(s) = \int_s^t u_k'$.

*A bound.* For $s < t$, Parseval's identity in $H_0$ gives $\sum_k \lvert u_k(t) - u_k(s) \rvert^2 = \lVert u(t) - u(s) \rVert^2 \le M^2 (t - s)^2$. Divide by $(t - s)^2$, keep the first $N$ terms, and let $s \to t$ at a point where $u_1, \dots, u_N$ are differentiable. This gives $\sum_{k \le N} \lvert u_k'(t) \rvert^2 \le M^2$. Outside a null set this holds for all $N$. There we put $w(t) = \sum_k u_k'(t) e_k$, with $\lVert w(t) \rVert \le M$, and $g_N(t) = \sum_{k > N} \lvert u_k'(t) \rvert^2$, which tends to $0$ as $N \to \infty$.

*The derivative.* Fix $N$, and let $q_h = (u(t + h) - u(t))/h$. The coordinates of $q_h$ are $a_k = \frac1h \int_t^{t + h} u_k'$, and $\lvert a_k \rvert^2 \le \frac1h \int_t^{t + h} \lvert u_k' \rvert^2$ by the Cauchy-Schwarz inequality, for $h > 0$ and in the same way for $h < 0$. Hence
$$ \lVert q_h - w(t) \rVert^2 \le \sum_{k \le N} \lvert a_k - u_k'(t) \rvert^2 + \frac{2}{h} \int_t^{t + h} g_N + 2 g_N(t) . $$
The function $g_N$ is integrable, with $g_N \le M^2$. By @thm:ldiff-ftc, $\frac1h \int_t^{t + h} g_N \to g_N(t)$ for almost every $t$. At points where also $u_1, \dots, u_N$ are differentiable, $\limsup_{h \to 0} \lVert q_h - w(t) \rVert^2 \le 4 g_N(t)$. Outside a null set this holds for every $N$. Let $N \to \infty$: $q_h \to w(t)$, so $u'(t) = w(t)$.
:::

## Existence and uniqueness

::: theorem thm:mxmn-flow (Evolution equations for maximal operators) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone on $H$, let $x \in \operatorname{dom} A$, and put $M = \lVert A^0 x \rVert$. There is exactly one Lipschitz curve $u \colon [0, \infty) \to H$ such that

1. $u(0) = x$;
2. $u(t) \in \operatorname{dom} A$ for every $t \ge 0$;
3. for almost every $t$, $u$ is differentiable at $t$ and $-u'(t) \in A u(t)$.

This curve is $M$-Lipschitz. If $v$ is the solution from $y \in \operatorname{dom} A$, then $\lVert u(t) - v(t) \rVert \le \lVert x - y \rVert$ for all $t$. The solutions $u_\lambda$ of $u_\lambda' = -A_\lambda u_\lambda$, $u_\lambda(0) = x$, satisfy $\lVert u_\lambda(t) - u(t) \rVert^2 \le \lambda M^2 t/2$.
:::

The plan of the proof. The Yosida approximation $A_\lambda$ is Lipschitz, so $u_\lambda' = -A_\lambda u_\lambda$ has a solution by Banach's fixed point theorem. Monotonicity bounds $\lVert u_\lambda' \rVert$ by $M$, and it gives a Cauchy estimate as $\lambda \downarrow 0$. The limit $u$ is Lipschitz, so it is differentiable almost everywhere by @lem:mxmn-lipschitz-curve. An integrated inequality and maximality give $-u' \in A u$.

::: proof
Write $J_\lambda = J_{\lambda A}$.

*Step 1: the Yosida equation.* Let $E$ be the space of continuous $v \colon [0, \infty) \to H$ with $\lVert v \rVert_E = \sup_t e^{-2t/\lambda} \lVert v(t) \rVert < \infty$. It is a Banach space. Put $\Phi(v)(t) = x - \int_0^t A_\lambda v(s) \, ds$. Since $A_\lambda$ is $(1/\lambda)$-Lipschitz by @prop:mxmn-yosida, $\lVert A_\lambda v(s) \rVert \le \lVert A_\lambda 0 \rVert + \lVert v(s) \rVert / \lambda$. So $\Phi$ maps $E$ into $E$, and
$$ \lVert \Phi(v)(t) - \Phi(w)(t) \rVert \le \frac1\lambda \int_0^t e^{2s/\lambda} \, ds \, \lVert v - w \rVert_E \le \frac12 e^{2t/\lambda} \lVert v - w \rVert_E . $$
So $\Phi$ is a contraction with constant $\frac12$, and @thm:cmap-banach gives a fixed point $u_\lambda$. It is $C^1$ with $u_\lambda' = -A_\lambda u_\lambda$ and $u_\lambda(0) = x$.

*Step 2: the derivative bound.* Fix $h > 0$. The curves $u_\lambda(t + h)$ and $u_\lambda(t)$ solve the same equation, so $\frac{d}{dt} \lVert u_\lambda(t + h) - u_\lambda(t) \rVert^2 = -2 \langle A_\lambda u_\lambda(t + h) - A_\lambda u_\lambda(t), u_\lambda(t + h) - u_\lambda(t) \rangle \le 0$. Hence $\lVert u_\lambda(t + h) - u_\lambda(t) \rVert \le \lVert u_\lambda(h) - x \rVert$. Divide by $h$ and let $h \downarrow 0$. With @prop:mxmn-yosida,
$$ \lVert A_\lambda u_\lambda(t) \rVert = \lVert u_\lambda'(t) \rVert \le \lVert A_\lambda x \rVert \le M . $$ {#eq:mxmn-flow-bound}

*Step 3: the Cauchy estimate.* Let $\lambda, \mu > 0$, and write $\alpha = \lVert A_\lambda u_\lambda(t) \rVert$ and $\beta = \lVert A_\mu u_\mu(t) \rVert$. Use $u_\lambda = J_\lambda u_\lambda + \lambda A_\lambda u_\lambda$ and $A_\lambda u_\lambda \in A(J_\lambda u_\lambda)$, as in the proof of @thm:mxmn-sum:
$$ \langle A_\lambda u_\lambda - A_\mu u_\mu, u_\lambda - u_\mu \rangle \ge \lambda \alpha^2 + \mu \beta^2 - (\lambda + \mu) \alpha \beta \ge - \tfrac14 (\lambda \beta^2 + \mu \alpha^2) \ge - \tfrac14 (\lambda + \mu) M^2 . $$
So $\frac{d}{dt} \frac12 \lVert u_\lambda - u_\mu \rVert^2 \le \frac14 (\lambda + \mu) M^2$, and
$$ \lVert u_\lambda(t) - u_\mu(t) \rVert^2 \le \tfrac12 (\lambda + \mu) M^2 t . $$ {#eq:mxmn-flow-cauchy}

*Step 4: the limit.* By @eq:mxmn-flow-cauchy, $u_\lambda$ converges uniformly on each $[0, T]$ to a continuous $u$ with $u(0) = x$. Letting $\mu \downarrow 0$ in @eq:mxmn-flow-cauchy gives the bound on $\lVert u_\lambda(t) - u(t) \rVert^2$. By @eq:mxmn-flow-bound each $u_\lambda$ is $M$-Lipschitz, so $u$ is $M$-Lipschitz. Also $\lVert J_\lambda u_\lambda(t) - u_\lambda(t) \rVert = \lambda \lVert A_\lambda u_\lambda(t) \rVert \le \lambda M$, so $J_\lambda u_\lambda(t) \to u(t)$. The values $A_\lambda u_\lambda(t) \in A(J_\lambda u_\lambda(t))$ have norm at most $M$. A weakly convergent subsequence and @prop:mxmn-closed-graph give a point of $A u(t)$. This proves (2).

*Step 5: the inclusion.* Let $(a, b) \in \operatorname{gra} A$. Since $u_\lambda - a = (J_\lambda u_\lambda - a) + \lambda A_\lambda u_\lambda$ and $A$ is monotone,
$$ \langle A_\lambda u_\lambda, u_\lambda - a \rangle \ge \langle b, J_\lambda u_\lambda - a \rangle \ge \langle b, u_\lambda - a \rangle - \lambda M \lVert b \rVert . $$
So $\frac{d}{dt} \frac12 \lVert u_\lambda - a \rVert^2 \le \langle b, a - u_\lambda \rangle + \lambda M \lVert b \rVert$. Integrate from $s$ to $t$ and let $\lambda \downarrow 0$:
$$ \tfrac12 \lVert u(t) - a \rVert^2 - \tfrac12 \lVert u(s) - a \rVert^2 \le \int_s^t \langle b, a - u(r) \rangle \, dr \qquad (s < t) . $$ {#eq:mxmn-flow-integral}
By @lem:mxmn-lipschitz-curve, $u$ is differentiable at almost every $s$. At such $s$, divide @eq:mxmn-flow-integral by $t - s$ and let $t \downarrow s$. This gives $\langle u'(s), u(s) - a \rangle \le \langle b, a - u(s) \rangle$, that is $\langle u(s) - a, -u'(s) - b \rangle \ge 0$. This holds for all $(a, b) \in \operatorname{gra} A$, so maximality gives $-u'(s) \in A u(s)$.

*Step 6: uniqueness and contraction.* Let $u$ and $v$ be Lipschitz curves that satisfy (1) to (3) from $x$ and $y$. The function $\varphi(t) = \lVert u(t) - v(t) \rVert^2$ is Lipschitz on each $[0, T]$, so it is absolutely continuous. At almost every $t$, $\varphi'(t) = -2 \langle -u'(t) + v'(t), u(t) - v(t) \rangle \le 0$ by monotonicity. By @thm:ldiff-ftc, $\varphi(t) - \varphi(0) = \int_0^t \varphi' \le 0$. So $\lVert u(t) - v(t) \rVert \le \lVert x - y \rVert$, and $x = y$ gives $u = v$.
:::

Write $S_t x = u(t)$. If $u$ is the solution from $x$, then the curve $t \mapsto u(t + s)$ is Lipschitz and satisfies (1) to (3) from $u(s)$. So uniqueness gives $S_{t + s} = S_t S_s$. Each $S_t$ is nonexpansive on $\operatorname{dom} A$. So it extends to a nonexpansive map on the closure of $\operatorname{dom} A$, and the semigroup law persists by continuity.

::: example ex:mxmn-abs-flow (The flow of the absolute value)
For $A = \partial \lvert \cdot \rvert$ and $x > 0$, the curve $u(t) = \max(x - t, 0)$ is $1$-Lipschitz and satisfies (1) to (3). So it is the solution. The implicit Euler scheme $x_k = J_{h A} x_{k - 1}$ is the proximal point algorithm with constant steps. With $h = 0.25$ from $x_0 = 1$, soft thresholding gives $0.75, 0.5, 0.25, 0, 0$, which equals $u(k h)$ exactly. The Yosida flow with $\lambda = 0.1$ has $u_\lambda' = -1$ until $u_\lambda = 0.1$ at $t = 0.9$, and then $u_\lambda(t) = 0.1 e^{-(t - 0.9)/0.1}$. It never reaches $0$. At $t = 1$, $\lvert u_\lambda(1) - u(1) \rvert^2 = 0.00135$, well below the bound $\lambda M^2 t/2 = 0.05$.
:::

The function `ImplicitEuler` in `examples/C17/splitting/` runs this scheme. It calls the proximal point listing of @sec:mxmn-splitting with the constant steps $\lambda_k = h$.

Without maximality the problem can have no solution. Let $A$ be $\partial \lvert \cdot \rvert$ without the value at $0$, so $A x = \{ \operatorname{sign} x \}$ for $x \ne 0$. From $x = 1$, a solution would satisfy $u' = -1$ while $u > 0$. It reaches $0$ at $t = 1$, where $A 0 = \emptyset$. So no Lipschitz curve satisfies (1) to (3) from $x = 1$.

## Gradient flows

::: proposition prop:mxmn-gradient-flow (Gradient flows of convex functions) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $f \in \Gamma_0(H)$ have a minimizer, let $S$ be the set of minimizers, and let $S_t$ be the semigroup of $A = \partial f$, extended to the closure of $\operatorname{dom} f$. Let $x$ lie in that closure, and put $d = \operatorname{dist}(x, S)$.

1. For every $t > 0$, $f(S_t x) - \min f \le d^2/(2t)$. In particular $S_t x \in \operatorname{dom} f$.
2. $S_t x$ converges weakly to a point of $S$ as $t \to \infty$.
:::

The curve $t \mapsto S_t x$ is the **convex gradient flow** of $f$ from $x$.

::: proof
By @cor:cvsd-dense-domain, $\operatorname{dom} \partial f$ is dense in $\operatorname{dom} f$. So the closures of $\operatorname{dom} \partial f$ and $\operatorname{dom} f$ agree, and the extension of $S_t$ is defined on the closure of $\operatorname{dom} f$.

(1) First let $x \in \operatorname{dom} \partial f$, and let $z \in S$. Use the Yosida curves $u_\lambda$, and write $p = J_{\lambda A} u_\lambda(t)$ and $g = A_\lambda u_\lambda(t) \in \partial f(p)$. The subgradient inequality gives $\langle g, z - p \rangle \le f(z) - f(p)$. With $u_\lambda = p + \lambda g$ and $M_{\lambda f}(u_\lambda) = f(p) + \frac\lambda2 \lVert g \rVert^2$ from @thm:mxmn-subdifferential,
$$ \frac{d}{dt} \tfrac12 \lVert u_\lambda - z \rVert^2 = \langle g, z - p \rangle - \lambda \lVert g \rVert^2 \le f(z) - M_{\lambda f}(u_\lambda(t)) . $$
By @thm:mxmn-subdifferential, $\nabla M_{\lambda f} = A_\lambda$, so the chain rule gives $\frac{d}{dt} M_{\lambda f}(u_\lambda(t)) = - \lVert A_\lambda u_\lambda(t) \rVert^2 \le 0$. Integrate the display over $[0, t]$ and use that $M_{\lambda f}(u_\lambda(\cdot))$ does not increase:
$$ f(J_{\lambda A} u_\lambda(t)) - f(z) \le M_{\lambda f}(u_\lambda(t)) - f(z) \le \frac{\lVert x - z \rVert^2}{2t} . $$
As $\lambda \downarrow 0$, $J_{\lambda A} u_\lambda(t) \to S_t x$ by Step 4 of the proof of @thm:mxmn-flow. Lower semicontinuity of $f$ gives $f(S_t x) - f(z) \le \lVert x - z \rVert^2/(2t)$. Take the infimum over $z \in S$.

Now let $x$ lie in the closure of $\operatorname{dom} f$, and take $x_n \in \operatorname{dom} \partial f$ with $x_n \to x$. Then $S_t x_n \to S_t x$, and $\operatorname{dist}(x_n, S) \to d$. Lower semicontinuity gives $f(S_t x) \le \liminf f(S_t x_n) \le \min f + d^2/(2t)$.

(2) Each $z \in S$ has $0 \in \partial f(z)$, so the constant curve $z$ is the solution from $z$, and $S_t z = z$. So $\lVert S_{t + s} x - z \rVert = \lVert S_s S_t x - S_s z \rVert \le \lVert S_t x - z \rVert$, and $\lVert S_t x - z \rVert$ converges as $t \to \infty$. Let $t_n \to \infty$. By (1), $f(S_{t_n} x) \to \min f$. A weak cluster point $y$ of $(S_{t_n} x)$ has $f(y) \le \min f$ by @prop:lcvf-weak-lsc, so $y \in S$. @lem:mxmn-opial shows that $S_{t_n} x$ converges weakly to a point of $S$. Two sequences $t_n \to \infty$ and $t_n' \to \infty$ give the same limit, because the merged sequence $t_1, t_1', t_2, t_2', \dots$ also tends to $\infty$. So $S_t x$ converges weakly.
:::

For $f = \lvert \cdot \rvert$ and $x > 0$, part (1) says $\max(x - t, 0) \le x^2/(2t)$. This holds because $x^2 - 2t(x - t) = (x - t)^2 + t^2 \ge 0$.

On $\mathbb{R}^2$ the flow of $f(x) = \lvert x_1 \rvert + \frac12 x_2^2$ acts on each coordinate apart. The first coordinate follows @ex:mxmn-abs-flow, and the second one decays as $e^{-t}$. @fig:mxmn-flow shows five of these curves.

::: figure fig:mxmn-flow {fig=c17-mxmn-flow width=0.75}
Level sets of $f(x) = \lvert x_1 \rvert + \frac12 x_2^2$ and its gradient flow from five starting points. The flow is $u_1(t) = \operatorname{sign}(x_1) \max(\lvert x_1 \rvert - t, 0)$ and $u_2(t) = x_2 e^{-t}$. Each curve reaches the axis $x_1 = 0$ at the time $t = \lvert x_1 \rvert$, and then moves along the axis toward the minimizer $0$.
:::

Weak convergence in (2) cannot be improved to norm convergence in general.

::: theorem thm:mxmn-baillon (Baillon's example, stated) {lean="none: stated without proof"}
There are a Hilbert space $H$, a function $f \in \Gamma_0(H)$ with a minimizer, and a point $x \in \operatorname{dom} f$ with this property. As $t \to \infty$, $S_t x$ converges weakly to a minimizer of $f$, and it does not converge in norm.

This is stated from Peypouquet and Sorin [@peypouquetsorin2009, Section 7], who describe the example of Baillon [@baillon1978] on $\ell^2$. It is not proved here.
:::

::: check chk:mxmn-flow
1. Find $S_t x$ for $f(x) = \frac12 x^2$ on $\mathbb{R}$. Check part (1) of @prop:mxmn-gradient-flow.
2. For $A x = \{ x \}$ on $\mathbb{R}$, find $u_\lambda$ and the limit $u$.
3. For the rotation of @sec:mxmn-opening, find $S_t x$. Is it a gradient flow?
:::
