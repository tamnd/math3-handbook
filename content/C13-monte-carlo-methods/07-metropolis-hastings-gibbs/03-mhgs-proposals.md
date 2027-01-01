---
title: Random walk and independence proposals
---

@thm:mhgs-detailed-balance holds for every proposal, and so it says nothing about the choice. Two choices cover most uses. A random walk proposal moves a short way from the present point. An independence proposal draws a new point from a fixed law, whatever the present point is. In this section $E = \mathbb{R}^d$ or a measurable subset of it, and $\lambda$ is the Lebesgue measure.

## Random walk Metropolis

::: definition def:mhgs-random-walk-metropolis (Random walk Metropolis) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Let $g$ be a probability density on $\mathbb{R}^d$ with $g(-z) = g(z)$ for all $z$. The Metropolis-Hastings chain with the proposal kernel $q(x, y) = g(y - x)$ is **random walk Metropolis** with the step density $g$.
:::

Here $q(y, x) = g(x - y) = g(y - x) = q(x, y)$, so the proposal cancels in @eq:mhgs-alpha. For $\pi(x) > 0$ and $g(y - x) > 0$,
$$ \alpha(x, y) = \min\Bigl( 1, \frac{\pi(y)}{\pi(x)} \Bigr) . $$
The chain of @sec:mhgs-opening is [[random-walk-metropolis|random walk Metropolis]] with the normal step density of the covariance $h^2 I$. In Chapter 6 a density bounded below gave small sets for the AR(1) chain (@prop:gssc-ar1-small). For random walk Metropolis the same idea works, with one more step: the rejections can make the density of $P(x, \cdot)$ small, so we need bounds on $\pi$ too.

::: proposition prop:mhgs-rwm-irreducible (Random walk Metropolis reaches every set) {lean="none: Mathlib has no Metropolis-Hastings kernel and no small sets"}
Let $\pi$ be a continuous probability density on $\mathbb{R}^d$ with $\pi(x) > 0$ for all $x$. Let $g$ be a symmetric step density, and let $c > 0$ and $\delta > 0$ be such that $g(z) \ge c$ for $|z| < \delta$. Then random walk Metropolis is $\lambda$-irreducible and aperiodic. Each compact set $K$ is small. If $K \subseteq B(0, \rho_0)$ for a $\rho_0 > 0$, then $K$ is $(m, \varepsilon, \nu)$-small. Here $m$ is the least integer with $m > 4 \rho_0 / \delta$, $\nu$ is the uniform law on $B(0, \rho_0)$, and $\varepsilon > 0$ is some constant.
:::

::: proof
Fix $\rho_0 > 0$ and the integer $m$ of the statement, and let $K'$ be the closed ball of the radius $\rho_0 + m\delta/2$ about $0$. It is compact, and $\pi$ is continuous and positive, so there are $0 < m_0 \le M_0$ with $m_0 \le \pi \le M_0$ on $K'$. Let $p(x, y) = \alpha(x, y) g(y - x)$ be the density of the part of $P(x, \cdot)$ that moves. For $x, y \in K'$ with $|y - x| < \delta$,
$$ p(x, y) \ge c \min\Bigl( 1, \frac{m_0}{M_0} \Bigr) = c' . $$
Since $P(x, dy) \ge p(x, y) \, dy$, induction on $k$ and Tonelli's theorem give $P^k(x, B) \ge \int_B p^{(k)}(x, y) \, dy$, where $p^{(1)} = p$ and $p^{(k+1)}(x, y) = \int p^{(k)}(x, z) p(z, y) \, dz$.

*Claim.* Let $c_1 = c'$ and $c_{k+1} = c_k c' \lambda(B(0, \delta/4))$. For $x \in B(0, \rho_0)$, $1 \le k \le m$ and $|y - x| < k\delta/2$, we have $p^{(k)}(x, y) \ge c_k$. For $k = 1$ this is the bound on $p$, since $x$ and $y$ lie in $K'$. Let the claim hold for some $k < m$, and let $|y - x| = t < (k+1)\delta/2$. Choose the point $w$ on the segment from $x$ to $y$ at the distance $s = \max(0, t - 3\delta/4)$ from $x$. Then $s \le k\delta/2 - \delta/4$, so the ball $B(w, \delta/4)$ lies in $B(x, k\delta/2)$. It also lies in $B(y, \delta)$, since $t - s + \delta/4 \le \delta$. For $z$ in this ball, $p^{(k)}(x, z) \ge c_k$ by the claim, and $p(z, y) \ge c'$, since $z$ and $y$ lie in $K'$ and $|y - z| < \delta$. So $p^{(k+1)}(x, y) \ge c_k c' \lambda(B(0, \delta/4)) = c_{k+1}$.

*Small sets.* Let $x \in K$ and $y \in B(0, \rho_0)$. Then $|y - x| < 2\rho_0 < m\delta/2$, so $p^{(m)}(x, y) \ge c_m$, and for every Borel set $B$,
$$ P^m(x, B) \ge c_m \lambda\bigl( B \cap B(0, \rho_0) \bigr) = \varepsilon \, \nu(B) , \qquad \varepsilon = c_m \lambda\bigl( B(0, \rho_0) \bigr) . $$
This is @eq:gssc-minorization.

*Irreducibility.* Let $\lambda(A) > 0$ and $x \in \mathbb{R}^d$. Choose $\rho_0 > |x|$ so large that $\lambda(A \cap B(0, \rho_0)) > 0$. The small set bound for $K = \{x\}$ gives $P^m(x, A) > 0$ with $m \ge 1$. So $P$ is $\lambda$-irreducible (@def:gssc-phi-irreducible).

*Aperiodicity.* By @thm:mhgs-detailed-balance, $\pi$ is an invariant probability, so @def:gssc-aperiodic applies. Suppose that $P$ is periodic, with disjoint sets $E_1, \ldots, E_k$ as in that definition, and put $E_{k+1} = E_1$. Since $\pi(E_1) > 0$, there is a point $x \in E_1$. Take $\rho_0 > |x| + \delta$ in the claim. For $|y - x| < \delta/2$ the claim gives $p^{(1)}(x, y) \ge c_1$ and $p^{(2)}(x, y) \ge c_2$. Now $P(x, E_2) = 1$, and $P^2(x, E_3) = \int P(x, dz) P(z, E_3) = 1$, since $P(z, E_3) = 1$ for $z \in E_2$. So
$$ c_1 \lambda\bigl( B(x, \delta/2) \setminus E_2 \bigr) \le P(x, E_2^c) = 0 , \qquad c_2 \lambda\bigl( B(x, \delta/2) \setminus E_3 \bigr) \le P^2(x, E_3^c) = 0 . $$
Hence almost every point of $B(x, \delta/2)$ lies in $E_2 \cap E_3$. But $E_2$ and $E_3$ are disjoint; for $k = 2$, $E_3 = E_1$. This contradicts $\lambda(B(x, \delta/2)) > 0$. So $P$ is aperiodic.
:::

The proof gives $m$ explicitly but a poor $\varepsilon$, which decays fast in $m$ and in the dimension. A constant of this kind proves that the chain works. It does not say how fast, and Chapter 8 measures the speed in other ways.

The proposition also gives convergence, if we accept two stated results. Since $\pi > 0$, a $\lambda$-irreducible chain is $\pi$-irreducible. Tierney proved that a $\pi$-irreducible Metropolis-Hastings chain is Harris recurrent [@tierney1994, Corollary 2]. Then @thm:gssc-orey gives $d_{TV}(P^n(x, \cdot), \pi) \to 0$ for every start $x$. For the banana with the normal step, all of this holds: take $\delta = h$ and $c = e^{-1/2}/(2\pi h^2)$.

## The independence sampler

::: definition def:mhgs-independence-sampler (Independence sampler) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Let $q$ be a probability density on $E$. The Metropolis-Hastings chain with the proposal kernel $q(x, y) = q(y)$, which does not depend on $x$, is the **independence sampler** with the proposal $q$.
:::

The proposals of an [[independence-sampler|independence sampler]] are i.i.d., but the chain is not, since a rejection repeats the present point. It looks like rejection sampling, and the next result shows the link. Let $w = \pi / q$ on the set where $q > 0$. As in importance sampling, $w$ is the *weight*.

::: proposition prop:mhgs-independence-form (The acceptance of the independence sampler) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Let $q > 0$ wherever $\pi > 0$. For $x$ with $\pi(x) > 0$ and $y$ with $q(y) > 0$,
$$ \alpha(x, y) = \min\Bigl( 1, \frac{w(y)}{w(x)} \Bigr) . $$ {#eq:mhgs-independence-alpha}
:::

::: proof
Since $\pi(x) > 0$, also $q(x) > 0$, so $w(x) > 0$, and $\pi(x) q(x, y) = \pi(x) q(y) > 0$. By @eq:mhgs-alpha,
$$ \alpha(x, y) = \min\Bigl( 1, \frac{\pi(y) q(x)}{\pi(x) q(y)} \Bigr) = \min\Bigl( 1, \frac{\pi(y)/q(y)}{\pi(x)/q(x)} \Bigr) = \min\Bigl( 1, \frac{w(y)}{w(x)} \Bigr) . $$
:::

So the chain leaves a point of high weight rarely. If $w \le M$ on $\{\pi > 0\}$, then $P(x, B) \ge \pi(B)/M$ for all $x$ and $B$ (@exr:gssc-independence-doeblin). The whole space is then small with $m = 1$ and $\varepsilon = 1/M$, and Doeblin's theorem (@thm:gssc-doeblin) bounds the distance to $\pi$ after $n$ steps by $(1 - 1/M)^n$. If $w$ is not bounded, the chain can stay at a point of large weight for a long time.

## A gamma target

Let $\pi(x) = x e^{-x}$ on $(0, \infty)$, the gamma law with the mean $2$. Take the exponential proposal $q(y) = \beta e^{-\beta y}$ with a rate $\beta > 0$. Then
$$ w(x) = \frac{x \, e^{-(1 - \beta) x}}{\beta} . $$
For $\beta = 1/2$, $w(x) = 2x e^{-x/2}$ has its maximum $M = 4/e = 1.4715$ at $x = 2$. So $P(x, \cdot) \ge \varepsilon \pi$ with $\varepsilon = e/4 = 0.6796$, from every start. For $\beta = 2$ the proposal has the mean $1/2$ and a thin tail, and $w(x) = x e^{x}/2$ is not bounded. The rejection probability $r(x)$ tends to $1$ as $x \to \infty$. The program computes $r(2) = 0.9013$, $r(5) = 0.9974$ and $r(8) = 0.999916$. From $x = 8$ the chain stays for about $11944$ steps on average.

The program runs $10^5$ steps of both chains from $x = 1$ with the seed $(2026, 73)$.

| Rate $\beta$ | Accepted | Mean | Standard error | Longest stay |
| --- | --- | --- | --- | --- |
| $1/2$ | $0.758$ | $2.007$ | $0.006$ | $9$ |
| $2$ | $0.216$ | $2.028$ | $0.093$ | $1486$ |

By batch means with $50$ batches, the acceptance fractions have the standard errors $0.0015$ and $0.0072$, and the means have the standard errors in the table. Both means are close to $2$, but the standard error for $\beta = 2$ is fifteen times larger. The chain with $\beta = 2$ is still $\pi$-invariant and still converges. It spends most of its time in the bulk of $\pi$, where it moves, and then it sits at a point in the tail for a long time. Under $\pi$ the set $(8, \infty)$ has the mass $9e^{-8} = 0.0030$, so a path of $10^5$ steps should spend about $300$ steps there. One visit there lasts thousands of steps. A few long stays dominate the estimates, and the batch means error can be too small. @fig:mhgs-trace shows both paths.

::: check chk:mhgs-proposals

1. For random walk Metropolis with $g$ the uniform density on $[-1, 1]$ and $\pi$ the standard normal density, what is $\alpha(0, y)$?
2. In @prop:mhgs-rwm-irreducible, let $d = 1$, $\delta = 1$ and $K = [-3, 3]$. Which $m$ does the proof give?
3. For the gamma target and $\beta = 1$, compute $w$. Why does the chain fail to move away from large $x$?
:::
