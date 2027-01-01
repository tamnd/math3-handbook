---
title: Solutions
---

## Check yourself

::: answer chk:mhgs-opening

1. The map $(x, y) \mapsto (x, u)$ with $u = y - x^2$ is one to one on $\mathbb{R}^2$ with the Jacobian $1$. The density of $(x, u)$ is $(2\pi)^{-1} e^{-x^2/2 - u^2/2}$, so $x$ and $u$ are independent standard normal variables. Then $y = x^2 + u$, and $\operatorname{Var} y = \operatorname{Var}(x^2) + \operatorname{Var} u = (3 - 1) + 1 = 3$, since $\mathbb{E} x^4 = 3$.
2. No. $\pi(0, 1)/\pi(0, 0) = e^{-1/2} < 1$, so the proposal is accepted with the probability $e^{-1/2}$. For $(2, 0)$ the exponent is $-2 - 16/2 = -10$, so the probability is $e^{-10}$.
3. It accepted $0.0018$ of its proposals, so it moved about $0.0018 \cdot 10^5 = 180$ times.
:::

::: answer chk:mhgs-kernel

1. Where $\pi(x) q(x, y) > 0$, the factors $q(y, x) = q(x, y)$ cancel in @eq:mhgs-alpha. Where $q(x, y) = 0$, the convention gives $\alpha = 1$, but the proposal never goes to these $y$, so the value plays no part in @eq:mhgs-kernel.
2. If $q(x, y) > 0$, then $\alpha(x, y) = \min(1, 0) = 0$. The chain never accepts such a $y$, so from a point of positive density it stays in $\{\pi > 0\}$.
3. On the set $\{\pi(x) = 0\}$ both sides of @eq:mhgs-min are $0$, and the term $r(x) \pi(x)$ is $0$. So this set adds nothing to either side of the reversibility identity. The chain can do anything there, since $\pi$ gives the set no mass.
:::

::: answer chk:mhgs-proposals

1. For $|y| \le 1$, $\alpha(0, y) = \min(1, e^{-y^2/2}) = e^{-y^2/2}$. For $|y| > 1$ the proposal density is $0$, and the value does not matter.
2. The ball $B(0, \rho_0)$ must contain $K$, so $\rho_0 > 3$. Then $m$ is the least integer with $m > 4 \rho_0$. For $3 < \rho_0 < 13/4$, this gives $m = 13$.
3. For $\beta = 1$, $w(x) = x$. From $x$, a proposal $y$ is accepted with the probability $\min(1, y/x)$. So $1 - r(x) = \int_0^\infty \min(1, y/x) e^{-y} \, dy \le 1/x$, since the mean of $y$ is $1$. From a large $x$ the chain moves with the probability at most $1/x$ per step.
:::

::: answer chk:mhgs-gibbs

1. For $0 < y < 1$, $\pi(x, y)$ is constant in $x$ on $(y, 1)$ and $0$ elsewhere. So given $y$, $x$ is uniform on $(y, 1)$.
2. No: @def:mhgs-random-scan asks for $p_2 > 0$. The kernel is $K_1$, which never changes $y$. It leaves $\pi$ invariant, but from a fixed start the law of $y$ stays a point mass, so it does not converge to $\pi$.
3. One. For $\rho = 0$, a sweep sets $x' = \xi_1$ and $y' = \xi_2$, independent of the start. After one sweep the state has the law $\pi$ exactly.
:::

::: answer chk:mhgs-data-augmentation

1. $(1 + \rho^2)/(1 - \rho^2) = (5/4)/(3/4) = 5/3$.
2. Let $\pi_X$ be symmetric with the variance $1$, and $\varphi(x) = x$. Then $\langle \varphi, P\varphi \rangle_{\pi_X} = \mathbb{E}[X_0 \cdot (-X_0)] = -1 < 0$. The theorem gives $\ge 0$ for every data augmentation kernel, so this chain is not one.
3. Here $\pi(x \mid y) = \pi_X(x)$ for almost every $y$. So $P(x, dx') = \pi_X(x') \, \lambda_X(dx')$, and the chain draws i.i.d. points from $\pi_X$.
:::

::: answer chk:mhgs-slice

1. The level $U$ is uniform on $(0, 1)$, and $S(U) = (0, 1)$. So $X'$ is uniform on $(0, 1)$, independent of $x$: the chain makes i.i.d. draws from $\pi$.
2. $e^{-z^2/2} > u$ means $z^2 < -2 \log u$. So $S(u) = (-\sqrt{-2 \log u}, \sqrt{-2 \log u})$.
3. With a fixed level $u$, every step draws from the uniform law on $S(u)$. That chain has the uniform law on $S(u)$ as its invariant law, not $\pi$. The proof of @prop:mhgs-slice-invariant needs the level drawn from its conditional law given $x$ at each step.
:::

::: answer chk:mhgs-peskun

1. The two inequalities give $P(x, y) = Q(x, y)$ for $x \ne y$. Each row sums to $1$, so $P(x, x) = 1 - \sum_{y \ne x} P(x, y) = Q(x, x)$.
2. $Q = I$ is irreducible only if $E$ has one point. Every kernel $P$ has $P \succeq I$, since $I$ is $0$ off the diagonal. Peskun's theorem needs $Q$ irreducible, so it says nothing here. For a nonconstant $f$ the average along $Q$ is $f(X_0)$, and $n$ times its variance tends to $\infty$.
3. $\pi(0) P_M(0, 2) = \frac16 \cdot \frac12 = \frac1{12}$ and $\pi(2) P_M(2, 0) = \frac12 \cdot \frac16 = \frac1{12}$.
:::

::: answer chk:mhgs-scaling

1. By @eq:mhgs-acceptance-limit, $a_d(\ell) = \mathbb{E}[2\Phi(-\frac{\ell}{2}\sqrt{R/d})]$, and the integrand lies in $[0, 1]$. Since $R > 0$ almost surely, the integrand tends to $2\Phi(0) = 1$ as $\ell \to 0$ and to $0$ as $\ell \to \infty$. Dominated convergence gives the two limits.
2. The step should grow. By the table, $0.62$ in dimension $1000$ belongs to $\ell \approx 1$, and the best value is $\ell = 2.38$. So the step should grow by a factor of about $2.4$.
:::

::: answer chk:mhgs-next

1. The proposal density is positive on $(0, \infty)$, so $P(x, A) > 0$ for every $x$ and every $A$ with $\pi(A) > 0$. Then $P$ is $\pi$-irreducible. It is aperiodic: in a cycle $E_1, \ldots, E_d$ with $d \ge 2$, a point $x \in E_1$ would have $P(x, E_1) = 0$, but $\pi(E_1) > 0$. Tierney's theorem with @thm:gssc-orey gives convergence in total variation. This result gives no rate. The long stays in the tail make the convergence slow and the variance of the averages large.
:::

## Exercises

::: solution exr:mhgs-symmetric-alpha
Where $\pi(x) q(x, y) > 0$, the factors $q(y, x) = q(x, y)$ cancel, and $\alpha(x, y) = \min(1, \pi(y)/\pi(x))$. If also $\pi(y) > 0$, then $\pi(y) q(y, x) > 0$, and $\alpha(y, x) = \min(1, \pi(x)/\pi(y))$. One of the ratios $\pi(y)/\pi(x)$ and $\pi(x)/\pi(y)$ is at least $1$, so one of the two values is $1$.

For the geometric law, $\pi(x + 1)/\pi(x) = \theta < 1$ for $x \ge 0$. For $x \ge 1$, the move up is accepted with the probability $\theta$ and the move down always:
$$ P(x, x + 1) = \frac{\theta}{2} , \qquad P(x, x - 1) = \frac12 , \qquad P(x, x) = \frac{1 - \theta}{2} . $$
At $x = 0$ the proposal $-1$ has $\pi(-1) = 0$, so $\alpha(0, -1) = 0$. Hence $P(0, 1) = \theta/2$ and $P(0, 0) = 1 - \theta/2$. As a check, $\pi(x) \theta/2 = (1 - \theta)\theta^{x+1}/2 = \pi(x + 1)/2$ for $x \ge 0$.
:::

::: solution exr:mhgs-three-states
The ratios are $\pi(1)/\pi(0) = 1$, $\pi(2)/\pi(0) = \pi(2)/\pi(1) = 2$ and $\pi(0)/\pi(2) = \pi(1)/\pi(2) = 1/2$. Each proposal has the probability $1/2$, so
$$ P = \begin{pmatrix} 0 & 1/2 & 1/2 \\ 1/2 & 0 & 1/2 \\ 1/4 & 1/4 & 1/2 \end{pmatrix} . $$
Detailed balance: $\pi(0) P(0, 1) = \frac14 \cdot \frac12 = \pi(1) P(1, 0)$, and $\pi(0) P(0, 2) = \frac18 = \frac12 \cdot \frac14 = \pi(2) P(2, 0)$. The pair $(1, 2)$ is the same as the pair $(0, 2)$. Finally,
$$ P^2(0, 0) = P(0, 1) P(1, 0) + P(0, 2) P(2, 0) = \frac14 + \frac18 = \frac38 . $$
:::

::: solution exr:mhgs-bivariate-conditional
The density of $(X, Y)$ is proportional to $e^{-Q/2}$ with
$$ (1 - \rho^2) \, Q = \frac{x^2}{\sigma_1^2} - \frac{2 \rho x y}{\sigma_1 \sigma_2} + \frac{y^2}{\sigma_2^2} = \Bigl( \frac{x}{\sigma_1} - \frac{\rho y}{\sigma_2} \Bigr)^2 + (1 - \rho^2) \frac{y^2}{\sigma_2^2} . $$
So $Q = (x - \rho \sigma_1 y/\sigma_2)^2 / (\sigma_1^2 (1 - \rho^2)) + y^2/\sigma_2^2$. For fixed $y$, the density in $x$ is proportional to $\exp(-(x - \rho \sigma_1 y/\sigma_2)^2/(2 \sigma_1^2 (1 - \rho^2)))$. This is the stated normal law. With $\sigma_1 = \sigma_2 = 1$ the mean is $\rho y$ and the variance $1 - \rho^2$, which is the first update of @eq:mhgs-gibbs-normal. The second follows by symmetry.
:::

::: solution exr:mhgs-independence-rejection
Here $w(x) = 2x$, and by @eq:mhgs-independence-alpha, $\alpha(x, y) = \min(1, y/x)$. So
$$ 1 - r(x) = \int_0^x \frac{y}{x} \, dy + \int_x^1 dy = \frac{x}{2} + 1 - x , \qquad r(x) = \frac{x}{2} . $$
The weight satisfies $w \le 2$, and $\sup w = 2$, so $M = 2$. By @exr:gssc-independence-doeblin and @thm:gssc-doeblin, $d_{TV}(\mu P^n, \pi) \le (1 - 1/2)^n = 2^{-n}$ for every start $\mu$.
:::

::: solution exr:mhgs-barker
Let $a = \pi(x) q(x, y)$ and $b = \pi(y) q(y, x)$. If $a + b > 0$, then $\pi(x) q(x, y) a_B(x, y) = ab/(a + b)$, which is symmetric in $x$ and $y$. If $a + b = 0$, both sides are $0$. Also $0 \le a_B \le 1$, so $P_{a_B}$ is reversible by the remark after @thm:mhgs-detailed-balance.

Let $a > 0$ and $t = b/a$. Then $a_B = t/(1 + t)$ and $\alpha = \min(1, t)$. If $t \le 1$, then $1 \le 1 + t \le 2$ gives $t/2 \le a_B \le t$. If $t > 1$, then $1/2 < a_B < 1$. In both cases $\alpha/2 \le a_B \le \alpha$.

On a finite set, let $P$ be irreducible. Its invariant law $\pi$ is then positive on $E$. For $x \ne y$ we get $P_{a_B}(x, y) \ge P(x, y)/2$, so $P_{a_B}$ has the same positive entries off the diagonal and is irreducible. By @prop:mhgs-metropolis-optimal, $P \succeq P_{a_B}$, and @thm:mhgs-peskun gives $\sigma^2(f, P) \le \sigma^2(f, P_{a_B})$.
:::

::: solution exr:mhgs-scan-not-reversible
The conditional laws are the same for both coordinates. Given the other coordinate $0$, the coordinate is $0$ with the probability $(1/2)/(1/2 + 1/6) = 3/4$. Given the other coordinate $1$, it is $0$ or $1$ with the probability $1/2$ each. A sweep from $x$ draws $a$ given $x_2$ and then $b$ given $a$, so $K(x, (a, b)) = \pi_1(a \mid x_2) \pi_2(b \mid a)$. The rows depend on $x_2$ only. In the order $(0, 0), (0, 1), (1, 0), (1, 1)$, they are
$$ x_2 = 0 : \ \Bigl( \frac{9}{16}, \frac{3}{16}, \frac18, \frac18 \Bigr) , \qquad x_2 = 1 : \ \Bigl( \frac38, \frac18, \frac14, \frac14 \Bigr) . $$
The law of $x_2$ under $\pi$ is $(2/3, 1/3)$. So $\pi K = \frac23 (\frac{9}{16}, \frac{3}{16}, \frac18, \frac18) + \frac13 (\frac38, \frac18, \frac14, \frac14) = (\frac12, \frac16, \frac16, \frac16) = \pi$.

But $\pi(0, 1) K((0, 1), (1, 0)) = \frac16 \cdot \frac14 = \frac{1}{24}$, while $\pi(1, 0) K((1, 0), (0, 1)) = \frac16 \cdot \frac{3}{16} = \frac{1}{32}$. So $K$ is not reversible.
:::

::: solution exr:mhgs-palindrome
*The hint.* For $\varphi = \mathbf{1}_A$ and $\psi = \mathbf{1}_B$, $\langle \varphi, R\psi \rangle_\pi = \int_A R(x, B) \, \pi(dx)$. So the identity for indicators is reversibility. By linearity it extends to simple functions. Each bounded measurable function is a uniform limit of simple functions, and $|\langle \varphi, R\psi \rangle_\pi| \le \|\varphi\|_\infty \|\psi\|_\infty$. So the identity extends to all bounded measurable functions.

*The palindrome.* Let $S = R_1 \cdots R_m R_m \cdots R_1$. Each $R_i$ maps bounded measurable functions to bounded measurable functions. Move the $2m$ factors of $S$ to the left side one at a time, from the left:
$$ \langle \varphi, R_1 R_2 \cdots R_1 \psi \rangle_\pi = \langle R_1 \varphi, R_2 \cdots R_1 \psi \rangle_\pi = \langle R_2 R_1 \varphi, R_3 \cdots R_1 \psi \rangle_\pi = \cdots . $$
At the end the left side carries $R_1 R_2 \cdots R_m R_m \cdots R_1$ in this order, which is $S$ again. So $\langle \varphi, S\psi \rangle_\pi = \langle S\varphi, \psi \rangle_\pi$, and $S$ is reversible.

*The Gibbs case.* The law $K_d(x, \cdot)$ depends only on $x_{-d}$, and $K_d$ does not change $x_{-d}$. So
$$ K_d K_d(x, B) = \int \pi_d(z \mid x_{-d}) \, K_d((x_{-d}, z), B) \, \lambda_d(dz) = K_d(x, B) \int \pi_d(z \mid x_{-d}) \, \lambda_d(dz) = K_d(x, B) . $$
Hence $K_1 \cdots K_d K_d \cdots K_1 = K_1 \cdots K_{d-1} K_d K_{d-1} \cdots K_1$, a reversible scan of $2d - 1$ updates.
:::

::: solution exr:mhgs-da-mixture
Let $\phi$ be the standard normal density. The joint density is $\pi(x, y) = \frac12 \phi(x - (2y - 1)\mu)$, and $\pi_X(x) = \frac12 (\phi(x + \mu) + \phi(x - \mu))$. Since $\phi(x - \mu)/\phi(x + \mu) = e^{2\mu x}$,
$$ \pi(1 \mid x) = \frac{1}{1 + e^{-2\mu x}} , \qquad \pi(0 \mid x) = \frac{1}{1 + e^{2\mu x}} . $$
By @eq:mhgs-da-kernel, $P(x, dx') = \bigl( \pi(0 \mid x) \phi(x' + \mu) + \pi(1 \mid x) \phi(x' - \mu) \bigr) dx'$.

From $Y = 0$ a sweep draws $X \sim \mathcal{N}(-\mu, 1)$ and then $Y' = 1$ with the probability $\pi(1 \mid X)$. Let $W = 2\mu X$. Then $W \sim \mathcal{N}(-v/2, v)$ with $v = 4\mu^2$, and $a = \mathbb{E}[(1 + e^{-W})^{-1}]$.

For $t \le 0$, $(1 + e^{-t})^{-1} = e^t/(1 + e^t)$ lies between $e^t/2$ and $e^t$. For $t > 0$ it lies in $[1/2, 1]$. So $\frac12 \min(1, e^t) \le (1 + e^{-t})^{-1} \le \min(1, e^t)$. The identity in the proof of @prop:mhgs-gaussian-acceptance gives $\mathbb{E} \min(1, e^W) = 2\Phi(-\sqrt{v}/2) = 2\Phi(-\mu)$. Taking means, $\Phi(-\mu) \le a \le 2\Phi(-\mu)$. For $\mu = 3$, a sweep changes the mode with the probability at most $2\Phi(-3) = 0.0027$.
:::

::: solution exr:mhgs-slice-bimodal
(a) For $f(x) = 1$ the level $U$ lies in $(0, 1)$, and $S(U) = (-3, -1) \cup (1, 3)$. The new point is uniform on this set of the length $4$, so it lies in the other interval with the probability $2/4 = 1/2$.

(b) Let $x \in (1, 3)$. The first interval is $(L, L + 1)$ with $L \in (x - 1, x) \subset (0, 3)$. Stepping out moves $L$ by $1$ to the left only while $f(L) > u$, that is, while $L \in (1, 3)$. From such an $L$ the next value lies in $(0, 2)$. So $L$ stays in $(0, 3)$, and in the same way $R$ stays in $(1, 4)$. Shrinkage draws points in $(L, R) \subset (0, 4)$ and accepts only points with $f > u$, which lie in $(1, 3)$. So the new point lies in $(1, 3)$, and by induction the chain never leaves.

(c) Let $w = 3$, $m \ge 1$ and $x \in (1, 2)$. The first interval $(L, L + 3)$ has $L$ uniform on $(x - 3, x)$, and $(x - 3, -1)$ is a nonempty part of $(-3, -1)$. With a positive probability $L \in (x - 3, -1)$. Then the first point of shrinkage lies in $(L, -1)$ with a positive probability, and it is accepted, since $f = 1 > u$ there. So the chain moves to $(-3, -1)$ with a positive probability.
:::

::: solution exr:mhgs-gibbs-variance
Here $Pg(x) = \mathbb{E}[g(\rho^2 x + \sqrt{1 - \rho^4} \, \zeta)] = \rho^2 x/(1 - \rho^2)$. So $g(x) - Pg(x) = x(1 - \rho^2)/(1 - \rho^2) = x$. The function $f(x) = x$ has the mean $0$ under $\pi = \mathcal{N}(0, 1)$, so $\bar f = f$, and $\pi(g) = 0$. Then $\langle x, g \rangle_\pi = 1/(1 - \rho^2)$ and $\langle x, x \rangle_\pi = 1$, and
$$ \frac{2}{1 - \rho^2} - 1 = \frac{1 + \rho^2}{1 - \rho^2} . $$
:::

::: solution exr:mhgs-two-state-peskun
A kernel on $\{0, 1\}$ is fixed by $a = P(0, 1)$ and $b = P(1, 0)$ in $[0, 1]$. Reversibility at the only pair says $pa = (1 - p)b$, so $b = pa/(1 - p)$. Since $p \le 1/2$, $b \le a \le 1$ for every $a \in [0, 1]$.

The kernel is irreducible if and only if $a > 0$. Then $\bar f = \mathbf{1}_{\{1\}} - (1 - p)$ has $\bar f(0) = -(1 - p)$ and $\bar f(1) = p$. The space $L^2_0$ has the dimension $1$, so $P\bar f = \lambda \bar f$, and the trace of $P$ gives $\lambda = 1 - a - b = 1 - a/(1 - p)$. The Poisson equation has the solution $g = \bar f/(1 - \lambda)$, and $\langle \bar f, \bar f \rangle_\pi = p(1 - p)^2 + (1 - p)p^2 = p(1 - p)$. By @lem:mhgs-variance-formula,
$$ \sigma^2(\mathbf{1}_{\{1\}}, P) = p(1 - p) \frac{1 + \lambda}{1 - \lambda} = p(1 - p) \Bigl( \frac{2(1 - p)}{a} - 1 \Bigr) . $$
This decreases in $a$, so it is least for $a = 1$, where it is $p(1 - p)(1 - 2p)$. The Metropolis kernel proposes the other state and accepts the move from $0$ with $\min(1, (1 - p)/p) = 1$, so it has $a = 1$. For $p = 1/2$ the variance is $0$: the chain alternates.
:::

::: solution exr:mhgs-acceptance-compute
The function `HighDimRun` in `examples/C13/mcmc` does the case $d = 1000$ and $\ell = 2.38$ with the seed $(2026, 78)$. It accepts $0.240$ of the proposals with a standard error of $0.0031$, against $a_{1000}(2.38) = 0.2343$. The other cases change the two constants in the function. Each rate should lie within a few standard errors of the table.

For the jumps, the first coordinate moves by $(\ell/\sqrt{d}) Z_1$ when the proposal is accepted. So $d$ times the mean squared jump is $\ell^2 \, \mathbb{E}[Z_1^2 \alpha(X, Y)]$. By symmetry in the coordinates, $Z_1^2$ may be replaced by $R/d$ with $R = |Z|^2$. Given $Z$, the mean of $\alpha$ is $2\Phi(-\frac{\ell}{2}\sqrt{R/d})$, by the proof of @prop:mhgs-gaussian-acceptance. Hence
$$ d \, \mathbb{E}[(\Delta X_1)^2] = \ell^2 \, \mathbb{E}\Bigl[ \frac{R}{d} \, 2\Phi\Bigl( -\frac{\ell}{2} \sqrt{R/d} \Bigr) \Bigr] . $$
The difference from $\ell^2 a_d(\ell)$ is at most $\ell^2 \mathbb{E}|R/d - 1| \le \ell^2 \sqrt{2/d}$. So the two agree for large $d$, and their limit is the speed $h(\ell)$ of @thm:mhgs-optimal-scaling.
:::

::: solution exr:mhgs-rwm-gap
Let $\delta \le 2$ and $x \in (1, 3)$. The proposal $y$ lies in $(x - \delta, x + \delta) \subset (-1, 5)$. If $y \in (1, 3)$, then $\pi(y) = \pi(x)$ and $y$ is accepted. Otherwise $\pi(y) = 0 < \pi(x)$ and $\alpha(x, y) = 0$. So $P(x, (1, 3)) = 1$, and by induction $P^n(x, (1, 3)) = 1$ for all $n$. Since $\pi((-3, -1)) = 1/2$, the chain is not $\pi$-irreducible.

For $x \in (1, 3)$, $\alpha(x, y)$ is the same for $\pi$ and for the uniform density $\pi'$ on $(1, 3)$, since both are constant on $(1, 3)$ and $0$ outside it. So $P$ agrees on $(1, 3)$ with the Metropolis kernel of $\pi'$. By @thm:mhgs-detailed-balance, $\pi' P = \pi'$, and $\pi' \ne \pi$.

Let $\delta > 2$. Inside the support $\pi$ is constant, so $P(x, dy) \ge (2\delta)^{-1} dy$ on $(x - \delta, x + \delta) \cap \{\pi > 0\}$. For $x \in (1, 3)$ this interval contains $(1, 3)$, since $\delta > 2$. In the same way it contains $(-3, -1)$ for $x \in (-3, -1)$. For $z \in (1, \min(3, \delta - 1))$ it meets $(-3, -1)$ in an interval of positive length, since $z - \delta < -1$. Let $A$ have $\pi(A) > 0$, and let $x \in (1, 3)$.

- If $\lambda(A \cap (1, 3)) > 0$, then $P(x, A) \ge \lambda(A \cap (1, 3))/(2\delta) > 0$.
- Otherwise $\lambda(A \cap (-3, -1)) > 0$. The chain enters $(1, \min(3, \delta - 1))$ with a positive probability, then $(-3, -1)$, then $A$. So $P^3(x, A) > 0$.

The case $x \in (-3, -1)$ is the mirror image. For $x$ outside the support, $\alpha(x, \cdot) = 1$, so the chain makes uniform steps of the size up to $\delta$ until it enters the support. This happens within finitely many steps with a positive probability. So the chain is $\pi$-irreducible.
:::

::: solution exr:mhgs-two-block-spectrum
By @eq:mhgs-two-block, $\langle \varphi, P\varphi \rangle_{\pi_X} = \int (E\varphi)^2 \pi_Y \, d\lambda_Y \ge 0$. By the Cauchy-Schwarz inequality for the law $\pi(\cdot \mid y)$, $(E\varphi)^2 \le E(\varphi^2)$. In the proof of @thm:mhgs-two-block, $\int E(\varphi^2) \pi_Y \, d\lambda_Y = \langle \varphi, \varphi \rangle_{\pi_X}$. This gives the upper bound. The same steps give $|\langle \varphi, P\psi \rangle_{\pi_X}| \le \|\varphi\| \|\psi\|$, so $P$ is a bounded self-adjoint operator on $L^2(\pi_X)$.

Work in the complex space $L^2(\pi_X)$, where the bounds hold for $\langle \varphi, P\varphi \rangle$ in the same way. Let $\lambda < 0$. Then $\langle \varphi, (P - \lambda)\varphi \rangle \ge |\lambda| \|\varphi\|^2$, and the Cauchy-Schwarz inequality gives $\|(P - \lambda)\varphi\| \ge |\lambda| \|\varphi\|$. So $P - \lambda$ is one to one and has a closed range. The orthogonal complement of the range is the kernel of $(P - \lambda)^* = P - \lambda$, which is $\{0\}$. So $P - \lambda$ is onto, with an inverse of the norm at most $1/|\lambda|$. For $\lambda > 1$ the same argument works with $\langle \varphi, (\lambda - P)\varphi \rangle \ge (\lambda - 1)\|\varphi\|^2$.

Let $\lambda = s + it$ with $t \ne 0$. Since $\langle \varphi, (P - s)\varphi \rangle$ is real, the imaginary part of $\langle \varphi, (P - \lambda)\varphi \rangle$ is $-t\|\varphi\|^2$. So $\|(P - \lambda)\varphi\| \ge |t| \|\varphi\|$, and the argument above applies with $(P - \lambda)^* = P - \bar\lambda$. Hence the spectrum lies in $[0, 1]$.
:::

::: solution exr:mhgs-tierney-peskun
We follow [@tierney1998, Lemma 3 and Theorem 4]. We take the diagonal $\Delta = \{(x, x)\}$ measurable, as for a Borel subset of $\mathbb{R}^d$.

(a) For $\pi$-almost every $x$, let $N(x, \cdot) = P_1(x, \cdot \setminus \{x\}) - P_2(x, \cdot \setminus \{x\})$. By the Peskun order this is a measure, with $N(x, \{x\}) = 0$ and $N(x, E) \le 1$. Both rows have the mass $1$, so $P_1(x, \cdot) - P_2(x, \cdot) = N(x, \cdot) - N(x, E) \delta_x$. The measures $\pi(dx) P_i(x, dy)$ are symmetric, and so are their restrictions to $\Delta^c$. Hence $\mu_N(dx, dy) = \pi(dx) N(x, dy)$ is a symmetric measure on $\Delta^c$. It satisfies $\int f(x)^2 \, d\mu_N \le \|f\|^2$, so by symmetry and the Cauchy-Schwarz inequality, $f(x) f(y)$ is $\mu_N$-integrable. Then
$$ \langle f, (P_1 - P_2) f \rangle_\pi = \int f(x) \bigl( f(y) - f(x) \bigr) \, \mu_N(dx, dy) = -\frac12 \int \bigl( f(x) - f(y) \bigr)^2 \, \mu_N(dx, dy) \le 0 . $$
The middle step averages the integral with the one in which $x$ and $y$ change places.

(b) A $\pi$-reversible Markov kernel $H$ is self-adjoint on $L^2(\pi)$ with $\|H\| \le 1$. For $0 \le \lambda < 1$, the Neumann series $\sum_k \lambda^k H^k$ converges in norm to $(I - \lambda H)^{-1}$, which is self-adjoint with the norm at most $1/(1 - \lambda)$. Since $(I + \lambda H)(I - \lambda H)^{-1} = 2(I - \lambda H)^{-1} - I$,
$$ v_\lambda(f, H) = 2 \langle f, (I - \lambda H)^{-1} f \rangle_\pi - \|f\|^2 . $$
For $\beta \in [0, 1]$ let $H_\beta = P_2 + \beta(P_1 - P_2)$, a $\pi$-reversible Markov kernel, and $A_\beta = I - \lambda H_\beta$. For $\beta, \beta' \in [0, 1]$,
$$ A_{\beta'}^{-1} - A_\beta^{-1} = A_{\beta'}^{-1} (A_\beta - A_{\beta'}) A_\beta^{-1} = (\beta' - \beta) \lambda \, A_{\beta'}^{-1} (P_1 - P_2) A_\beta^{-1} . $$
The norms of the inverses are at most $1/(1 - \lambda)$, so $\beta \mapsto A_\beta^{-1}$ is continuous in norm, and then differentiable with the derivative $\lambda A_\beta^{-1} (P_1 - P_2) A_\beta^{-1}$. Let $W(\beta) = \langle f, A_\beta^{-1} f \rangle_\pi$ and $u = A_\beta^{-1} f$. Since $A_\beta^{-1}$ is self-adjoint, $W'(\beta) = \lambda \langle u, (P_1 - P_2) u \rangle_\pi \le 0$, by (a) applied to $u$. So $W(1) \le W(0)$, which is $v_\lambda(f, P_1) \le v_\lambda(f, P_2)$.

(c) Let $\lambda \uparrow 1$ in (b). Limits in $[0, \infty]$ keep the order, so $v(f, P_1) \le v(f, P_2)$.
:::

::: solution exr:mhgs-lean-detailed-balance
For $i \ne j$, $(D_\pi M)(i, j) = \pi_i M(i, j) = Q(i, j) \min(\pi_i, \pi_j)$. This is symmetric in $i$ and $j$, since $Q$ and $\min$ are symmetric. The diagonal entries need no check. So $D_\pi M$ is symmetric, and this is detailed balance.

The Lean proof follows the same steps. After `ext i j` the goal is $\pi_j M(j, i) = \pi_i M(i, j)$. The case $i = j$ is closed by `rw [h]`. In the other case the lemma `mul_div_cancel₀` removes $\pi_j$ and $\pi_i$, and `min_comm` finishes. The writer checked the names `diagonal_mul`, `transpose_apply`, `of_apply`, `mul_div_cancel₀` and `min_comm` in the Mathlib source at the commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842. The file compiles without errors with Lean 4 v4.36.0 and this Mathlib commit, checked once on a build server.

```lean
example {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℝ) (hQ : Qᵀ = Q)
    (π : n → ℝ) (hπ : ∀ i, 0 < π i) :
    (diagonal π * metropolis Q π)ᵀ = diagonal π * metropolis Q π := by
  ext i j
  rw [transpose_apply, diagonal_mul, diagonal_mul]
  by_cases h : i = j
  · rw [h]
  · have hQji : Q j i = Q i j := congrFun (congrFun hQ i) j
    simp only [metropolis, of_apply, ite_eq_right h, ite_eq_right (Ne.symm h)]
    rw [mul_div_cancel₀ _ (hπ j).ne', mul_div_cancel₀ _ (hπ i).ne', hQji, min_comm]
```
:::
