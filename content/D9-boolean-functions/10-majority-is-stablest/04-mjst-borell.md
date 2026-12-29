---
title: Borell's theorem
---

This section proves that halfspaces are the most stable sets in Gaussian space. The proof of Mossel and Neeman [@mosselneeman2015], in the form of O'Donnell's exercises [@odonnell2014, Exercises 11.26 to 11.29], moves two functions by the noise operator and watches one number grow.

For $t \ge 0$ let $P_t = U_{e^{-t}}$ be the semigroup of Chapter 9, the Gaussian noise operator of @def:gsip-noise with $\rho = e^{-t}$. With $r = e^{-t}$ and $\sigma_t = \sqrt{1 - r^2}$,
$$ P_t h(x) = \mathbb{E}\big[ h(r x + \sigma_t W) \big] , $$
where $W$ has the law $\gamma_n$. By part 3 of @prop:gsip-noise, $P_0 h = h$ and $P_t P_u = P_{t + u}$ almost everywhere. The value $P_t h(x)$ is a mean of values of $h$, so $P_t$ keeps the bounds of $h$. Part 4 of @prop:gsip-noise says that $P_t h$ is smooth for $t > 0$. We need bounds on its derivatives as well. For a function $u$ with two derivatives let
$$ L u(x) = \Delta u(x) - \langle x, \nabla u(x) \rangle , $$
where $\Delta u = \sum_i \partial_i^2 u$. The operator $L$ moves $P_t$ forward in time, as part 4 of the next lemma shows.

## Four facts on the semigroup

::: lemma lem:mjst-semigroup (Facts on the semigroup) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $G \sim \gamma_n$.

1. Let $u$ be twice differentiable with continuous and bounded derivatives of order $1$ and $2$. Let $v$ be bounded and differentiable with a continuous and bounded gradient. Then $\mathbb{E}[v(G) \, L u(G)] = -\mathbb{E}[\langle \nabla v(G), \nabla u(G) \rangle]$.
2. Let $h$ be measurable with $\lvert h \rvert \le 1$, and let $t_0 > 0$. For $t \ge t_0$ the function $P_t h$ has continuous partial derivatives of all orders, and each one is bounded by a number that depends only on $n$, $t_0$ and the order.
3. Let $u$ have continuous and bounded partial derivatives of order $1$ and $2$. Then $\partial_i P_s u = e^{-s} P_s(\partial_i u)$ for $s \ge 0$, and so $\Delta P_s u = e^{-2s} P_s(\Delta u)$.
4. Let $h$ be as in part 2. Then for each $x$ and $t > 0$, $\frac{\partial}{\partial t} P_t h(x) = L P_t h(x)$.
:::

::: proof
*Part 1.* Let $n = 1$ first, and let $\varphi$ be the density of $N(0, 1)$. Since $\varphi'(x) = -x \varphi(x)$, we have $(u' \varphi)' = (u'' - x u') \varphi = (L u) \varphi$. Integration by parts on $[-R, R]$ (@thm:integration-by-parts) gives
$$ \int_{-R}^{R} v \, (L u) \, \varphi \, dx = \Big[ v u' \varphi \Big]_{-R}^{R} - \int_{-R}^{R} v' u' \varphi \, dx . $$
The bracket tends to $0$ as $R \to \infty$, since $v$ and $u'$ are bounded. The integrands are bounded by constants times $(1 + \lvert x \rvert) \varphi(x)$, which is integrable, so both integrals converge. For $n \ge 1$, the term $v \, (\partial_i^2 u - x_i \partial_i u)$ is the case $n = 1$ in the variable $x_i$, with the other variables fixed. Integrate first over $x_i$, by Fubini's theorem (@thm:fub-fubini), and sum over $i$.

*Part 2.* Let $r = e^{-t}$ and $\sigma = \sigma_t$. Then $P_t h(x) = \int h(y) \, k(x, y) \, dy$ with the kernel
$$ k(x, y) = (2\pi \sigma^2)^{-n/2} \exp\Big( -\frac{\lvert y - r x \rvert^2}{2 \sigma^2} \Big) . $$
Put $z = (y - r x)/\sigma$. Each derivative in $x_i$ of $k$ is $(r/\sigma) z_i k$, and each derivative in $x_i$ of $z_j$ is $-(r/\sigma)$ or $0$. So the partial derivative $\partial^\alpha$ in $x$ of order $m = \lvert \alpha \rvert$ of $k$ is $(r/\sigma)^m Q(z) \, k$, with a polynomial $Q$ of degree at most $m$ that depends only on $\alpha$. For $x$ in a ball $\lvert x \rvert \le R$ we have $\lvert y - r x \rvert^2 \ge \lvert y \rvert^2/2 - R^2$, so these derivatives are bounded by an integrable function of $y$. By @thm:mct-parameter-derivative, applied once for each derivative, we may differentiate under the integral. Back in the variable $z$,
$$ \begin{aligned} \partial^\alpha P_t h(x) &= \Big( \frac{r}{\sigma} \Big)^{m} \, \mathbb{E}\big[ h(r x + \sigma W) \, Q(W) \big] , \\ \lvert \partial^\alpha P_t h(x) \rvert &\le \Big( \frac{r}{\sigma} \Big)^{m} \mathbb{E} \lvert Q(W) \rvert . \end{aligned} $$
The quotient $r/\sigma = 1/\sqrt{e^{2t} - 1}$ decreases in $t$, so the bound at $t_0$ serves for all $t \ge t_0$. The derivatives are continuous by @thm:mct-dominated.

*Part 3.* Here $P_s u(x) = \mathbb{E}[u(e^{-s} x + \sigma_s W)]$, and the derivative of the integrand in $x_i$ is $e^{-s} (\partial_i u)(e^{-s} x + \sigma_s W)$, which is bounded. So @thm:mct-parameter-derivative gives the first formula. Apply it twice for the second one.

*Part 4.* Fix $t > 0$ and $x$, and let $u = P_{t/2} h$. Then $P_{t + \tau} h = P_{t/2 + \tau} u$ almost everywhere for $\lvert \tau \rvert < t/2$. Both sides are continuous in $x$ by part 2, so they agree at every point. Also by part 2 the derivatives of $u$ of all orders are continuous and bounded. Let $W_s = e^{-s} x + \sigma_s W$. Since $\frac{d}{ds} \sigma_s = e^{-2s}/\sigma_s$,
$$ \frac{d}{ds} u(W_s) = -e^{-s} \langle x, \nabla u(W_s) \rangle + \frac{e^{-2s}}{\sigma_s} \langle W, \nabla u(W_s) \rangle . $$
For $s$ in $[t/4, t]$ this is bounded by a constant times $1 + \lvert W \rvert$, which is integrable. So $\frac{d}{ds} P_s u(x)$ is the mean of the right side. Apply part 1 to the function $z \mapsto z_i$, for which $L z_i = -z_i$, and to $v(z) = \partial_i u(e^{-s} x + \sigma_s z)$. It gives $\mathbb{E}[W_i v(W)] = \mathbb{E}[\partial_i v(W)] = \sigma_s \mathbb{E}[\partial_i^2 u(W_s)]$. Hence
$$ \frac{d}{ds} P_s u(x) = -\langle x, e^{-s} P_s(\nabla u)(x) \rangle + e^{-2s} P_s(\Delta u)(x) = L P_s u(x) , $$
by part 3. At $s = t/2$ this is the claim.
:::

## The theorem

::: theorem thm:mjst-borell (Borell's theorem for two functions) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $n \ge 1$ and $0 \le \rho < 1$. Let $f, g \colon \mathbb{R}^n \to [0, 1]$ be measurable, and let $(G, G')$ be a $\rho$-correlated pair in $\mathbb{R}^n$. Then
$$ \mathbb{E}\big[ \Lambda_\rho(f(G), g(G')) \big] \le \Lambda_\rho\big( \mathbb{E}[f(G)], \ \mathbb{E}[g(G')] \big) . $$ {#eq:mjst-borell}
:::

We call it **Borell's noise stability theorem**.

::: proof
Write $J = \Lambda_\rho$, $\sigma = \sqrt{1 - \rho^2}$, $\mu = \mathbb{E}[f(G)]$ and $\nu = \mathbb{E}[g(G')]$.

*Step 1: values in $[\varepsilon, 1 - \varepsilon]$.* Let $0 < \varepsilon < \frac{1}{2}$, and let $f$ and $g$ take values in $[\varepsilon, 1 - \varepsilon]$. Put $f_t = P_t f$, $g_t = P_t g$ and
$$ \Psi(t) = \mathbb{E}\big[ J(f_t(G), g_t(G')) \big] \qquad (t \ge 0) . $$
The values of $f_t$ and $g_t$ lie in $[\varepsilon, 1 - \varepsilon]$. On the square $[\varepsilon, 1 - \varepsilon]^2$ the derivatives of $J$ of order $1$ and $2$ are continuous by @lem:mjst-matrix, so they are bounded.

*Step 2: $\Psi$ does not decrease on $(0, \infty)$.* Fix $t_0 > 0$, and let $t > t_0$. By part 4 of @lem:mjst-semigroup and the chain rule, the derivative in $t$ of the integrand of $\Psi$ is
$$ J_a(f_t(G), g_t(G')) \, L f_t(G) + J_b(f_t(G), g_t(G')) \, L g_t(G') . $$
The first derivatives of $J$ lie in $[0, 1]$ by @eq:mjst-derivatives. By part 2 of @lem:mjst-semigroup, $\lvert L f_t(x) \rvert \le c(1 + \lvert x \rvert)$ for $t \ge t_0$, with a constant $c$, and the same holds for $g_t$. So @thm:mct-parameter-derivative applies, and $\Psi'(t)$ is the mean of this sum.

Take the first term. Since $G' = \rho G + \sigma W$ with $W$ independent of $G$, Fubini's theorem writes its mean as $\mathbb{E}[v(G) \, L f_t(G)]$, with
$$ v(x) = \mathbb{E}\big[ J_a\big( f_t(x), \ g_t(\rho x + \sigma W) \big) \big] . $$
Here $v$ is bounded, and by @thm:mct-parameter-derivative its gradient is
$$ \nabla v(x) = \mathbb{E}\big[ J_{aa} \, \nabla f_t(x) + \rho J_{ab} \, \nabla g_t(\rho x + \sigma W) \big] , $$
where $J_{aa}$ and $J_{ab}$ are taken at $(f_t(x), g_t(\rho x + \sigma W))$. This gradient is continuous and bounded. Part 1 of @lem:mjst-semigroup, and Fubini's theorem again, give
$$ \mathbb{E}[v(G) \, L f_t(G)] = -\mathbb{E}\Big[ J_{aa} \lvert \nabla f_t(G) \rvert^2 + \rho J_{ab} \langle \nabla f_t(G), \nabla g_t(G') \rangle \Big] , $$
with $J_{aa}$ and $J_{ab}$ at $(f_t(G), g_t(G'))$. The pair $(G', G)$ is also $\rho$-correlated, so the second term is the same with the roles of $G$ and $G'$ changed. So with $u = \nabla f_t(G)$ and $w = \nabla g_t(G')$, two vectors in $\mathbb{R}^n$,
$$ \Psi'(t) = -\mathbb{E}\Big[ J_{aa} \lvert u \rvert^2 + 2 \rho J_{ab} \langle u, w \rangle + J_{bb} \lvert w \rvert^2 \Big] \ge 0 , $$
by part 2 of @lem:mjst-matrix at the point $(f_t(G), g_t(G'))$, since $\rho \ge 0$. So $\Psi$ does not decrease on $(t_0, \infty)$, and $t_0 > 0$ is arbitrary.

*Step 3: the two limits.* Since $h_0 = 1$, we have $\hat{f}(0) = \mu$. By part 2 of @prop:gsip-eigen and @eq:gsip-expansion,
$$ \lVert f_t - f \rVert_2^2 = \sum_\alpha \big( 1 - e^{-t \lvert \alpha \rvert} \big)^2 \hat{f}(\alpha)^2 , \qquad \lVert f_t - \mu \rVert_2^2 = \sum_{\alpha \ne 0} e^{-2t \lvert \alpha \rvert} \hat{f}(\alpha)^2 . $$
Each term is at most $\hat{f}(\alpha)^2$, and $\sum_\alpha \hat{f}(\alpha)^2 = \lVert f \rVert_2^2 \le 1$. Dominated convergence for sums (@thm:mct-dominated) gives $\lVert f_t - f \rVert_2 \to 0$ as $t \to 0$ and $\lVert f_t - \mu \rVert_2 \to 0$ as $t \to \infty$. The same holds for $g$ and $\nu$. Since $G$ and $G'$ have the law $\gamma_n$, part 4 of @prop:mjst-lambda and the inequality of Cauchy and Schwarz give
$$ \begin{aligned} \lvert \Psi(t) - \Psi(0) \rvert &\le \lVert f_t - f \rVert_2 + \lVert g_t - g \rVert_2 , \\ \lvert \Psi(t) - J(\mu, \nu) \rvert &\le \lVert f_t - \mu \rVert_2 + \lVert g_t - \nu \rVert_2 . \end{aligned} $$
By Step 2, $\Psi(t) \le \Psi(t')$ for $0 < t < t'$. Let $t \to 0$ and then $t' \to \infty$. This gives $\Psi(0) \le J(\mu, \nu)$, which is @eq:mjst-borell.

*Step 4: all values in $[0, 1]$.* For general $f$ and $g$ let $f^\varepsilon = \varepsilon + (1 - 2\varepsilon) f$ and $g^\varepsilon = \varepsilon + (1 - 2\varepsilon) g$. They take values in $[\varepsilon, 1 - \varepsilon]$, and $\lvert f^\varepsilon - f \rvert \le \varepsilon$ and $\lvert g^\varepsilon - g \rvert \le \varepsilon$. By the bound of part 4 of @prop:mjst-lambda, each side of @eq:mjst-borell moves by at most $2\varepsilon$. Let $\varepsilon \to 0$.
:::

The proof needs no smoothness of $f$ and $g$, and the sign of $\rho$ enters only in Step 2.

::: corollary cor:mjst-borell-stability (Halfspaces are the most stable sets) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $n \ge 1$, let $f, g \colon \mathbb{R}^n \to [0, 1]$ be measurable with means $\mu$ and $\nu$, and let $(G, G')$ be a $\rho$-correlated pair.

1. If $0 \le \rho < 1$, then $\mathbb{E}[f(G) g(G')] \le \Lambda_\rho(\mu, \nu)$. In particular $\Pr[G \in A, G' \in B] \le \Lambda_\rho(\gamma_n(A), \gamma_n(B))$ for measurable sets $A$ and $B$, with equality for parallel halfspaces as in part 1 of @prop:mjst-lambda.
2. If $-1 < \rho < 0$, then $\mathbb{E}[f(G) g(G')] \ge \Lambda_\rho(\mu, \nu)$.
:::

::: proof
*Part 1.* By part 5 of @prop:mjst-lambda, $\Lambda_\rho(a, b) \ge ab$ for $\rho \ge 0$. Apply this with $a = f(G)$ and $b = g(G')$, take means, and use @thm:mjst-borell. For $f = 1_A$ and $g = 1_B$, the product $f(G) g(G')$ is the indicator of the event.

*Part 2.* The pair $(G, -G')$ is $\lvert \rho \rvert$-correlated, since $-G' = \lvert \rho \rvert G + \sqrt{1 - \rho^2} \, (-W)$ and $-W$ has the law $\gamma_n$. Let $\tilde{g}(y) = 1 - g(-y)$, with values in $[0, 1]$. Its mean is $\mathbb{E}[\tilde{g}(-G')] = 1 - \nu$, since $-G'$ and $G'$ have the same law. Then $f(G) g(G') = f(G) - f(G) \tilde{g}(-G')$, and part 1 for $\lvert \rho \rvert$ gives
$$ \mathbb{E}[f(G) g(G')] \ge \mu - \Lambda_{\lvert \rho \rvert}(\mu, 1 - \nu) = \Lambda_\rho(\mu, \nu) , $$
by @eq:mjst-reflection.
:::

For $f = g$, part 1 says that the Gaussian noise stability of a function with values in $[0, 1]$ and mean $\mu$ is at most $\Lambda_\rho(\mu, \mu)$, and a halfspace attains this. Borell proved the theorem in 1985 by another method [@borell1985], and the notes give more history.

::: example ex:mjst-flow (The interval moves toward the half-line)
Take $n = 1$, $\rho = \frac{1}{2}$ and $f = g = 1_I$ for the interval $I = [-c, c]$ of @ex:mjst-two-sets. Then $f_t(x) = \Phi((c - rx)/\sigma_t) - \Phi((-c - rx)/\sigma_t)$ with $r = e^{-t}$. The program `examples/D9/stablest` sums over a grid of step $0.05$ on $[-8, 8]^2$ in $G$ and $W$. It finds $\Psi(0) = 0.27660$, $\Psi(0.5) = 0.3292$ and $\Psi(2) = 0.3333$. The flow carries the stability of the interval to that of the half-line. @fig:mjst-flow shows the functions $f_t$.
:::

::: figure fig:mjst-flow {fig=d9-mjst-flow width=0.9 panels=2}
The flow of @ex:mjst-flow for the interval $[-0.674, 0.674]$ and $\rho = \frac{1}{2}$. (a) The functions $f_t = P_t 1_I$ on $x \ge 0$, since they are even: $t = 0$ (the step), $t = 0.1$ (solid), $t = 0.5$ (dashed) and $t = 2$ (dotted, near the constant $\frac{1}{2}$). (b) The number $\Psi(t)$, on an axis that starts at $0.27$, rises from $0.27660$ to the dashed line $\frac{1}{3}$.
:::

::: check chk:mjst-borell

Let $f = g = 1_H$ for the halfspace $H = (-\infty, 0]$ on the line, and $\rho = \frac{1}{2}$. Find both sides of @eq:mjst-borell. Why do Steps 1 to 3 not apply to this $f$, and which step covers it?
:::
