---
title: Solutions
---

## Check yourself

::: answer chk:gssc-opening

1. Given $X_n$, the state $X_{n+1}$ is normal with the mean $\rho X_n$ and the variance $s^2 > 0$. A normal law gives the probability $0$ to each point. On $\mathbb{Z}$ the law of one step has atoms, so a fixed state can have a positive probability.
2. For $\rho = 0$ we have $s = 1$ and $X_n = \xi_n$ for $n \ge 1$, so $X_1, X_2, \ldots$ are i.i.d. standard normal. By the strong law the averages converge to $\mathbb{E} \xi_1^2 = 1$ and to $\mathbb{P}(|\xi_1| \le 1) = 0.6827$.
3. The variance is about $19 \cdot 0.6827 \cdot 0.3173 / 10^4 = 4.12 \cdot 10^{-4}$, so the standard deviation is about $0.0203$. The difference $0.7024 - 0.6827 = 0.0197$ is about one standard deviation. It is not far.
:::

::: answer chk:gssc-kernels

1. The chain is @exr:gssc-ar1-variance with $\rho = \frac12$ and $\sigma = 1$. The law $\mathcal{N}(0, 1/(1 - \frac14)) = \mathcal{N}(0, \frac43)$ is invariant.
2. In the last equality, $\int_B P(x, E) \, \pi(dx) = \pi(B)$. For a sub-Markov kernel we get only $\pi P(B) \le \pi(B)$.
3. By @exr:gssc-ar1-variance, $X_{10} \sim \mathcal{N}(0.9^{10} \cdot 3, 1 - 0.9^{20}) = \mathcal{N}(1.0460, 0.8784)$.
:::

::: answer chk:gssc-irreducible

1. Yes for $\mathcal{N}(0, 1)$: the law $P(x, \cdot)$ has a positive density, so $P(x, A) > 0$ for every $x$ and every Borel $A$ with $\mathcal{N}(0, 1)(A) > 0$. No for $\delta_0$: each $P^n(x, \cdot)$ is normal, so $P^n(x, \{0\}) = 0$ for all $n$ and $x$.
2. For $x \in D$ and $B \in \mathcal{E}$, $P^2(x, B) = \int P(x, dz) P(z, B) \ge \int_C P(x, dz) \, \varepsilon \nu(B) = P(x, C) \, \varepsilon \nu(B) \ge \delta \varepsilon \, \nu(B)$.
3. Take $B = E$: $1 = P^m(x, E) \ge \varepsilon \nu(E) = \varepsilon$.
:::

::: answer chk:gssc-splitting

1. Since $\beta(x', 0) + \beta(x', 1) = 1$, the two coins add up to $\check{P}(\check{x}, B \times \{0, 1\}) = Q(\check{x}, B)$. So the first value is $R(x, B)$ and the second is $\nu(B)$.
2. For $x \notin C$ the state $(x, 1)$ has the probability $\beta(x, 1) = 0$ under $\check{\mu}$ and after each step, so the value of $Q$ there plays no part in the law of the chain. A value is still needed, since $\check{P}$ must be a kernel on all of $\check{E}$, and $R(x, \cdot)$ is a measurable choice.
3. $\check{\mathbb{P}}(Y_0 = 1) = \check{\mu}(E \times \{1\}) = \int \beta(x, 1) \, \mu(dx) = \varepsilon \mu(C)$.
:::

::: answer chk:gssc-regeneration

1. The state $X_{\sigma_0}$ was drawn from $Q(\check{X}_{\sigma_0 - 1}, \cdot)$, which depends on the past. Only the next state is drawn from $\nu$, which does not depend on the past. So the fresh start is at $\sigma_0 + 1$.
2. Not in general: the event $\{T_1 = n\}$ depends on the coins $Y_0, \ldots, Y_{n-1}$, which are not functions of $X_0, \ldots, X_n$. It lies in $\check{\mathcal{F}}_n$, since $\{T_1 = n\} = \{\sigma_0 = n - 1\} \in \check{\mathcal{F}}_{n-1}$.
3. $T_1 = \sigma_0 + 1 \ge 1$ since $\sigma_0 \ge 0$. Also $\check{\mathbb{P}}_{\check{\nu}}(T_1 = 1) = \check{\mathbb{P}}_{\check{\nu}}(\check{X}_0 \in \alpha) = \check{\nu}(C \times \{1\}) = \varepsilon \nu(C)$.
:::

::: answer chk:gssc-harris

1. (H3) is used only in Step 2, for $\check{\mathbb{E}}[\sigma_0] < \infty$ and $m \le 2M/\varepsilon$. (H2) is used in Step 1, for the finite times $\rho_j$, and through Step 1 in Steps 3 and 5.
2. The states $X_{T_1}$ and $X_0$ are different random variables. They have the same law $\nu$ under $\check{\mathbb{P}}_{\check{\nu}}$, so only their means agree, and only the means enter $\lambda P(f) = \lambda(f)$.
3. (H1) holds with $\nu = \delta_1$, and (H3) holds with $\tau_C^+ = 1$ on $C$. (H2) fails, since from $2$ the chain never visits $1$. Every law $a \delta_1 + (1 - a) \delta_2$ with $a \in [0, 1]$ is invariant, so there are infinitely many.
:::

::: answer chk:gssc-ergodic

1. The start enters only in Step 1, through $\check{\mu}$, and so only in the delay $T_1$ and $Z_0$. Both are finite, so $Z_0 / n \to 0$, and $T_1$ does not change the limit of $N(n)/n$. The later cycles have the law under $\check{\mathbb{P}}_{\check{\nu}}$, which does not depend on $\mu$.
2. Apply the theorem to $f \wedge k \in L^1(\pi)$. Since $f \ge f \wedge k$, the lower limit of the averages of $f$ is at least $\pi(f \wedge k)$ almost surely. By monotone convergence $\pi(f \wedge k) \to \infty$, so the averages tend to $\infty$ almost surely.
3. With $b = 0.09379$, $\mathbb{E}_5 \tau_C \le V(5)/b = 5/0.09379 = 53.31$.
:::

::: answer chk:gssc-doeblin

1. Step 1 fails. It needs $\varepsilon > 0$ and $\nu$ with $P^m(x, \cdot) \ge \varepsilon \nu$ for all $x$, and @exr:gssc-ar1-two-step shows that no such pair exists. Without it there is no residual kernel on all of $E$ and no kernel $K$.
2. Here @eq:gssc-doeblin holds with $m = 1$ and $\varepsilon = 1$. We get $\mu P = \nu$ for every $\mu$, so $\pi = \nu$ and $d_{TV}(\mu P^n, \pi) = 0$ for $n \ge 1$. The bound $(1 - 1)^n = 0$ agrees.
3. On $\{X_n = X'_n, D_n = 0\}$ the kernel $K$ moves the two copies by independent draws from $R$, so they can separate again. The flag marks a meeting after which they stay together, and its law is simple: $\mathbb{P}(D_n = 0) = (1 - \varepsilon)^n$. A rule that tests $x = x'$ would also need the diagonal of $E \times E$ to be measurable.
:::

::: answer chk:gssc-next

1. For $x \in [0, 1]$ and $n \ge 1$, one of $P^n(x, \cdot)$ and $P^{n+1}(x, \cdot)$ is the uniform law on $[0, 1]$ and the other is the uniform law on $[2, 3]$. Their average is $\pi$ for every $n \ge 1$, so it converges. The same holds for $x \in [2, 3]$.
2. Let $E_1, \ldots, E_d$ be as in @def:gssc-aperiodic with $d \ge 2$, and take $x \in E_1$. Then $P(x, E_2^c) = 0$. Since $P(x, \cdot)$ has a positive density, $E_2^c$ has the Lebesgue measure $0$. So $E_1 \subseteq E_2^c$ has the Lebesgue measure $0$, and $\pi(E_1) = 0$ for $\pi = \mathcal{N}(0, 1)$. This is a contradiction.
:::

## Exercises

::: solution exr:gssc-ar1-variance
Let $v = \sigma^2/(1 - \rho^2)$. If $X_0 \sim \mathcal{N}(0, v)$ is independent of $\xi_1$, then $X_1 = \rho X_0 + \sigma \xi_1$ is normal with the mean $0$ and the variance $\rho^2 v + \sigma^2 = v$. So $\mathcal{N}(0, v)$ is invariant. From $X_0 = x$, induction on $n$ gives $X_n = \rho^n x + \sigma \sum_{k=1}^n \rho^{n-k} \xi_k$. This is normal with the mean $\rho^n x$ and the variance $\sigma^2 \sum_{j=0}^{n-1} \rho^{2j} = \sigma^2 (1 - \rho^{2n})/(1 - \rho^2)$.
:::

::: solution exr:gssc-ar1-two-step
By @exr:gssc-ar1-variance with $\sigma = s$, the variance is $s^2 (1 - \rho^{2m})/(1 - \rho^2) = 1 - \rho^{2m}$. Let $t = (1 - \rho^{2m})^{1/2}$ and let $Z$ be standard normal. For $|\rho|^m |x| > a$,
$$ P^m(x, [-a, a]) = \mathbb{P}(|\rho^m x + t Z| \le a) \le \mathbb{P}\bigl(|Z| \ge (|\rho|^m |x| - a)/t\bigr) , $$
which tends to $0$ as $|x| \to \infty$. Assume that $P^m(x, \cdot) \ge \varepsilon \nu$ for all $x$. Since $\nu([-a, a]) \to 1$ as $a \to \infty$, there is an $a$ with $\nu([-a, a]) > 0$. Then $0 < \varepsilon \nu([-a, a]) \le P^m(x, [-a, a])$ for all $x$, which is false for large $|x|$. For $\rho = 0$ we have $P(x, \cdot) = \mathcal{N}(0, 1)$ for every $x$. Doeblin's condition holds with $m = 1$, $\varepsilon = 1$ and $\nu = \mathcal{N}(0, 1)$, and $\mu P^n = \pi$ for $n \ge 1$.
:::

::: solution exr:gssc-ar1-reversible
The pair $(X, Y)$ is a linear image of the standard normal vector $(X, \xi)$, so it is a normal vector. Its means are $0$. Also $\operatorname{Var} X = 1$, $\operatorname{Var} Y = \rho^2 + (1 - \rho^2) = 1$ and $\operatorname{Cov}(X, Y) = \rho$. The pair $(Y, X)$ is also a normal vector with the same means and covariances, so the two pairs have the same law. With $\pi = \mathcal{N}(0, 1)$, for Borel sets $A$ and $B$,
$$ \int_A P(x, B) \, \pi(dx) = \mathbb{P}(X \in A, Y \in B) = \mathbb{P}(Y \in A, X \in B) = \int_B P(x, A) \, \pi(dx) . $$
:::

::: solution exr:gssc-doeblin-half
For $x \in [0, 1]$ and a Borel set $B \subseteq [0, 1]$, $P(x, B) = \int_B p(x, y) \, dy \ge \frac12 |B|$. So @eq:gssc-doeblin holds with $m = 1$, $\varepsilon = \frac12$ and the uniform law $\nu$ on $[0, 1]$. By @thm:gssc-doeblin there is a unique invariant law $\pi$, and $d_{TV}(\mu P^n, \pi) \le 2^{-n}$.
:::

::: solution exr:gssc-split-marginal
Since $\beta(\cdot, 0) + \beta(\cdot, 1) = 1$, we have $\check{P}(\check{x}, B \times \{0, 1\}) = Q(\check{x}, B)$. By the definition of $\check{P}$,
$$ \check{\mathbb{P}}_{\check{\mu}}(X_1 \in A, X_2 \in B) = \sum_{y} \int \mu(dx) \, \beta(x, y) \int Q((x, y), dx') \, \mathbf{1}_A(x') \sum_{y'} \beta(x', y') \, Q((x', y'), B) . $$
By @eq:gssc-mixture the inner sum over $y'$ is $P(x', B)$. Let $h = \mathbf{1}_A \, P(\cdot, B)$. The identity @eq:gssc-mixture holds for bounded measurable functions in place of sets, by linearity and monotone convergence. So the sum over $y$ of $\beta(x, y) \int Q((x, y), dx') h(x')$ is $Ph(x)$, and the whole is $\int \mu(dx) \int_A P(x, dx') P(x', B) = \mathbb{P}_\mu(X_1 \in A, X_2 \in B)$.

On $\{X_n \in C, Y_n = 1\}$, the Markov property of the split chain gives the conditional law $Q(\check{X}_n, \cdot) = \nu$ for $X_{n+1}$ given $\check{\mathcal{F}}_n$. For the chain $(X_n)$ to be a $P$-chain for $(\check{\mathcal{F}}_n)$, this law would have to be $P(X_n, \cdot)$. For the AR(1) chain with $C = [-1, 1]$ and $\mu = \delta_0$, the event $\{X_0 \in C, Y_0 = 1\}$ has the probability $\varepsilon > 0$, and $P(0, \cdot) \ne \nu$. Indeed, with $\varphi_s$ the density of $\mathcal{N}(0, s^2)$, the law $\nu$ has the density $\varphi_s(|y| + \rho)/\varepsilon$, and its ratio to $\varphi_s(y)$ is $e^{-(2\rho|y| + \rho^2)/(2s^2)}/\varepsilon$, which is not constant. So $(X_n)$ is a $P$-chain for its own filtration (Part 1 of @thm:gssc-nummelin-split), but not for the larger filtration that contains the coins.
:::

::: solution exr:gssc-residual-kernel
For $x \notin C$, $R(x, \cdot) = P(x, \cdot)$ is a probability. For $x \in C$, @eq:gssc-one-step gives $R(x, B) \ge 0$. The set function $R(x, \cdot)$ is a difference of two finite measures divided by $1 - \varepsilon$, so it is σ-additive, and $R(x, E) = (1 - \varepsilon)/(1 - \varepsilon) = 1$. The map $x \mapsto R(x, B) = \mathbf{1}_C(x) (P(x, B) - \varepsilon \nu(B))/(1 - \varepsilon) + \mathbf{1}_{C^c}(x) P(x, B)$ is measurable. So $R$ is a Markov kernel.

Now let $P(x, B) \ge \varepsilon \nu(B)$ hold for $x \in C$ with some $\varepsilon > 0$. With $B = E$ we get $1 \ge \varepsilon$. If $\varepsilon = 1$, then $P(x, B) \ge \nu(B)$ and $P(x, B^c) \ge \nu(B^c)$. The two sides add up to $1$, so both are equalities, and $P(x, \cdot) = \nu$ for $x \in C$.
:::

::: solution exr:gssc-cycle-length
For a measurable $h \ge 0$ on $\check{E}$, let $\check{\lambda}(h) = \check{\mathbb{E}}_{\check{\nu}}\bigl[\sum_{n=0}^{\sigma_0} h(\check{X}_n)\bigr]$. Take $h = \mathbf{1}_\alpha$. In the times $0, \ldots, \sigma_0$ the split chain is in $\alpha$ only at the time $\sigma_0$, which is finite by Step 3 of the proof of @thm:gssc-invariant-from-cycles. So $\check{\lambda}(\mathbf{1}_\alpha) = 1$.

Next, $\beta \mathbf{1}_\alpha = \varepsilon \mathbf{1}_C$. The event $\{\sigma_0 \ge n\}$ is decided by $\check{X}_0, \ldots, \check{X}_{n-1}$, so Part 2 of @thm:gssc-nummelin-split gives
$$ \check{\mathbb{E}}_{\check{\nu}}[\mathbf{1}_\alpha(\check{X}_n) ; \sigma_0 \ge n] = \varepsilon \, \check{\mathbb{E}}_{\check{\nu}}[\mathbf{1}_C(X_n) ; \sigma_0 \ge n] . $$
Sum over $n \ge 0$: $1 = \check{\lambda}(\mathbf{1}_\alpha) = \varepsilon \lambda(C) = \varepsilon m \pi(C)$, where $\lambda = m \pi$ is the measure of Step 4. So $m = 1/(\varepsilon \pi(C))$.
:::

::: solution exr:gssc-ar1-cycle-formula
The program `numbers` in `examples/C13/chains` does this with `Cycles` and `RatioEstimate`, with the seed $(2026, 72)$. Its estimate is $0.1608$ with the standard error $0.0020$, against $1 - \Phi(1) = 0.158655$: the difference is about one standard error. The mean cycle length is $38.32$ with the standard error $0.40$, against $1/(\varepsilon \pi(C)) = 37.61$, a difference of $1.8$ standard errors.
:::

::: solution exr:gssc-rotation
Let $\lambda$ be the Lebesgue measure on $[0, 1)$ and $t(x) = x + \theta \bmod 1$. Then $\lambda P(B) = \lambda(t^{-1}(B))$. The set $t^{-1}(B)$ is $B - \theta$ moved back into $[0, 1)$ in two pieces, so it has the measure $\lambda(B)$. Hence $\lambda$ is invariant.

Let $C$ be a nonempty $(m, \varepsilon, \nu)$-small set. For $x \in C$, $P^m(x, \cdot) = \delta_{t^m(x)}$, so $\varepsilon \nu(\{t^m(x)\}^c) \le 0$ and $\nu = \delta_{t^m(x)}$. So $t^m(x)$ is the same point for all $x \in C$. The map $t^m$ is one to one, so $C$ has one point.

Let $x = 0$, and let $A$ be the complement of the countable set $\{t^n(0) : n \ge 1\}$. Then $\lambda(A) = 1$, but $P^n(0, A) = 0$ for all $n \ge 1$. So $P$ is not φ-irreducible for $\varphi = \lambda$.
:::

::: solution exr:gssc-uniqueness-direct
(a) Under $\mathbb{P}_{\pi'}$ each $X_k$ has the law $\pi'$, since $\pi'$ is invariant. So $\mathbb{E}_{\pi'}\bigl[\frac1n \sum_{k<n} \mathbf{1}_A(X_k)\bigr] = \pi'(A)$. By @thm:gssc-ergodic-theorem with $\mu = \pi'$, these averages tend to $\pi(A)$ almost surely. They lie in $[0, 1]$, so bounded convergence gives $\pi'(A) = \pi(A)$.

(b) The uniform laws on $[0, 1]$ and on $[2, 3]$ are both invariant: each interval is closed, and on it the chain draws i.i.d. uniform points. For $C = [0, 1]$, (H1) holds with $\nu$ uniform on $[0, 1]$ and every $\varepsilon \in (0, 1)$, and (H3) holds with $\tau_C^+ = 1$ on $C$. (H2) fails, since from $x \in [2, 3]$ the chain never visits $C$. No σ-finite $\varphi \ne 0$ works. If $\varphi([0, 1]) > 0$, then $P^n(x, [0, 1]) = 0$ for $x \in [2, 3]$ and all $n$. If $\varphi([2, 3]) > 0$, the same holds with the two intervals exchanged.
:::

::: solution exr:gssc-independence-doeblin
First $W \ge 1$, since $1 = \int q w \le W$, and $\pi = q w$. The chain moves to a point of $B$ at least when it accepts a proposal in $B$, so
$$ P(x, B) \ge \int_B q(y) \min\Bigl(1, \frac{w(y)}{w(x)}\Bigr) dy \ge \int_B q(y) \frac{w(y)}{W} \, dy = \frac{\pi(B)}{W} . $$
The middle step uses $w(x) \le W$ and $w(y)/W \le 1$. (If $w(x) = 0$, the minimum is $1$.) So @eq:gssc-doeblin holds with $m = 1$, $\varepsilon = 1/W$ and $\nu = \pi$.

The law $\pi$ is invariant. For $x \ne y$ the moves satisfy $\pi(x) q(y) \min(1, w(y)/w(x)) = q(x) q(y) \min(w(x), w(y))$, which is symmetric in $x$ and $y$. The mass that stays at $x$ adds the same term $\int_{A \cap B} \pi(x) r(x) \, dx$ to both sides of @def:gssc-reversible-kernel, where $r(x)$ is the rejection probability. So $P$ is reversible with respect to $\pi$, and @prop:gssc-reversible-invariant applies. By @thm:gssc-doeblin, $\pi$ is the unique invariant law, and $d_{TV}(\mu P^n, \pi) \le (1 - 1/W)^n$.
:::

::: solution exr:gssc-cycle-variance
The program `numbers` does this with the seed $(2026, 71)$. It gives the estimate $0.0005$ of $\pi(f) = 0$ with the standard error $0.0023$, and $\mathbb{E} Z_1^2 / \mathbb{E} L_1 \approx 19.26$.

Under $\pi = \mathcal{N}(0, 1)$, $X_k = \rho^k X_0 + (\text{a normal variable independent of } X_0)$, by @exr:gssc-ar1-variance. So $\operatorname{Cov}(X_0, X_k) = \rho^k$, and
$$ 1 + 2 \sum_{k \ge 1} \rho^k = 1 + \frac{2\rho}{1 - \rho} = \frac{1 + \rho}{1 - \rho} = 19 . $$
Both numbers describe the variance of the average $\frac1n \sum_{k<n} X_k$, which is about $19/n$. The squared standard error of $\hat{\theta}$ in @sec:gssc-harris is $\sum_k Z_k^2 / (\sum_k L_k)^2$ for $\hat{\theta} \approx 0$. With $n = \sum_k L_k$ steps, this is about $(\mathbb{E} Z_1^2 / \mathbb{E} L_1)/n$. The value $19.26$ agrees with $19$.
:::

::: solution exr:gssc-null-recurrent
(a) (H1) holds with $\nu = P(0, \cdot) = \frac12 (\delta_{-1} + \delta_1)$ and any $\varepsilon \in (0, 1)$. For (H2), fix $N \ge 1$, and let $u(x)$ be the probability, from $x \in \{0, \ldots, N\}$, that the walk visits $0$ before $N$. From each point, $N$ steps $+1$ in a row leave $(0, N)$, so the walk leaves $(0, N)$ almost surely. Then $u(0) = 1$, $u(N) = 0$ and $u(x) = \frac12 (u(x - 1) + u(x + 1))$ for $0 < x < N$. So $u$ has constant differences, and $u(x) = 1 - x/N$. Hence $\mathbb{P}_x(\tau_C < \infty) \ge 1 - x/N$ for all $N$, so it is $1$. For $x < 0$ use the symmetry $x \mapsto -x$. An invariant probability $\pi$ satisfies $\pi(x) = \frac12 (\pi(x - 1) + \pi(x + 1))$, so $\pi(x) = \pi(0) + c x$ for a constant $c$. Since $\pi \ge 0$ on all of $\mathbb{Z}$, $c = 0$, and a constant $\pi$ with total mass $1$ does not exist.

(b) The walk is irreducible. It is recurrent, since $\mathbb{P}_0(\tau_C^+ < \infty) = \frac12 \mathbb{P}_1(\tau_C < \infty) + \frac12 \mathbb{P}_{-1}(\tau_C < \infty) = 1$. By @thm:cmc-invariant-measure, $\mu_0$ is an invariant measure, and its total mass is the mean excursion length $\mathbb{E}_0 \tau_C^+$. If this were finite, $\mu_0 / \mathbb{E}_0 \tau_C^+$ would be an invariant probability, against (a).

(c) From any start the walk visits $0$ at a finite time. After it, the return times to $0$ cut the path into excursions, which are i.i.d. by @prop:cmc-excursions-iid, with lengths of the mean $\mathbb{E}_0 \tau_C^+ = \infty$. The return times form a renewal process with the mean gap $\mu = \infty$. By @eq:renw-rate, its count up to the time $t$ divided by $t$ tends to $1/\infty = 0$. The number of $k < n$ with $X_k = 0$ is at most one more than this count at $t = n$, so the fraction tends to $0$ almost surely.
:::

::: solution exr:gssc-quadratic-drift
With $s^2 = 1 - \rho^2$, $PV(x) = 1 + \mathbb{E}(\rho x + s \xi)^2 = 1 + \rho^2 x^2 + 1 - \rho^2$. So
$$ PV(x) - V(x) = -(1 - \rho^2)(x^2 - 1) \le -3 (1 - \rho^2) \quad \text{for } |x| > 2 . $$
Let $b = 3(1 - \rho^2)$ and $K = \sup_{|x| \le 2} PV(x) = 2 + 3\rho^2$. By @lem:gssc-return-time, $\mathbb{E}_x \tau_C \le (1 + x^2)/(3(1 - \rho^2))$ for $|x| > 2$, and
$$ \mathbb{E}_x \tau_C^+ \le 1 + \frac{2 + 3\rho^2}{3(1 - \rho^2)} \quad \text{for } x \in C . $$
For $\rho = 0.9$ this is $1 + 4.43/0.57 = 8.772$.
:::

::: solution exr:gssc-small-sets-exist
(a) As $\eta \downarrow 0$ through $1/k$, the sets $G$ increase to the set of $(x, y, z) \in A^3$ with $p(x, y) > 0$ and $p(y, z) > 0$. This set has positive measure, so by continuity from below some $\eta = 1/k$ works.

(b) Then $G = \{(x, y, z) : (x, y) \in H, \, (y, z) \in H\}$. Let $D$ be the set of $u \in H$ such that the dyadic square $S_n(u)$ of side $2^{-n}$ that contains $u$ has $|H \cap S_n(u)| / |S_n(u)| \to 1$. By the density theorem, $|H \setminus D| = 0$. The sets $\{(x, y, z) : (x, y) \in H \setminus D\} = (H \setminus D) \times \mathbb{R}$ and $\{(x, y, z) : (y, z) \in H \setminus D\}$ are null in $\mathbb{R}^3$. So there is a point $(x, y, z) \in G$ with $(x, y) \in D$ and $(y, z) \in D$. Take $n$ so large that both squares of side $2^{-n}$ have the density at least $\frac34$. These squares are $I \times J$ and $J \times K$, with the same dyadic interval $J \ni y$.

(c) For $x \in I$ let $H_x = \{y : (x, y) \in H\}$ and $d(x) = |J \setminus H_x|$. By Fubini's theorem, $\int_I d(x) \, dx = |(I \times J) \setminus H| \le \frac14 |I| |J|$. By Markov's inequality, the set of $x \in I$ with $d(x) \ge \frac13 |J|$ has the measure at most $\frac34 |I|$. Let $I'$ be the rest of $I$, so $|I'| \ge \frac14 |I|$. For $x \notin A$ the set $H_x$ is empty, since $H \subseteq A^2$, so $d(x) = |J|$. Hence $I' \subseteq A$. In the same way, with $H^z = \{y : (y, z) \in H\}$ and $e(z) = |J \setminus H^z|$, the set $K'$ of $z \in K$ with $e(z) < \frac13 |J|$ has $|K'| \ge \frac14 |K|$. For $x \in I'$ and $z \in K'$, $|J \cap H_x \cap H^z| \ge |J| - d(x) - e(z) > \frac13 |J|$, and on this set $p(x, y) \ge \eta$ and $p(y, z) \ge \eta$. From $P(x, dy) \ge p(x, y) \, dy$, simple functions give $\int P(x, dy) g(y) \ge \int p(x, y) g(y) \, dy$ for measurable $g \ge 0$. So for $x \in I'$ and Borel $B$,
$$ P^2(x, B) \ge \int p(x, y) \int_B p(y, z) \, dz \, dy \ge \int_{B \cap K'} \int_{J \cap H_x \cap H^z} \eta^2 \, dy \, dz \ge \frac13 \eta^2 |J| \, |B \cap K'| . $$
So $I'$ is $(2, \varepsilon, \nu)$-small with $\varepsilon = \frac13 \eta^2 |J| |K'|$ and $\nu$ the uniform law on $K'$.
:::

::: solution exr:gssc-lean-reversible
With $A = E$, $\pi P(B) = \int_E P(x, B) \, \pi(dx) = \int_B P(x, E) \, \pi(dx) = \pi(B)$. This is @prop:gssc-reversible-invariant. In Mathlib, `Kernel.IsReversible κ π` is this equality of lower integrals for all measurable $A$ and $B$, and `Kernel.Invariant κ π` says `π.bind κ = π`. The theorem `IsReversible.invariant` proves the step. The writer checked its name and its hypotheses in the Mathlib source at the commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842, but did not compile the code.

```lean
import Mathlib

open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] {κ : Kernel α α} [IsMarkovKernel κ]
    {π : Measure α} (h : Kernel.IsReversible κ π) : Kernel.Invariant κ π :=
  h.invariant
```
:::
