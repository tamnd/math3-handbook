---
title: The Poisson equation
---

Let $\pi$ be the invariant probability of $P$ and let $f$ be a function with $\pi(|f|) < \infty$. The error of the chain average is $\frac1n \sum_{k<n} f(X_k) - \pi(f)$. A central limit theorem for it needs more than a rate for $P^n(x, \cdot)$, since the terms $f(X_k)$ are dependent. The Poisson equation turns the sum into a martingale plus two boundary terms, and Section 8.8 applies a martingale central limit theorem to it.

::: definition def:drmc-poisson-equation (Poisson equation of a chain) {lean="none: not in Mathlib; Mathlib has no Poisson equation for a kernel"}
Let $f$ be measurable with $\pi(|f|) < \infty$ and write $\bar f = f - \pi(f)$. A measurable function $g$ with $P|g| < \infty$ on $E$ solves the **Poisson equation of a chain** for $f$ if
$$ g - Pg = \bar f . $$ {#eq:drmc-poisson}
:::

The name comes from the Poisson equation $-\Delta u = f$ of analysis, with $I - P$ in place of $-\Delta$. If $P^n \bar f \to 0$ fast enough, the series $g = \sum_{n \ge 0} P^n \bar f$ is a candidate: formally $g - Pg = \sum_{n \ge 0} P^n \bar f - \sum_{n \ge 1} P^n \bar f = \bar f$. In words, $g(x) = \sum_{n \ge 0} \mathbb{E}_x[\bar f(X_n)]$ is the total excess of $f$ that the chain collects from $x$ before it forgets its start. The next result makes the formal step exact. Its hypotheses hold for random walk Metropolis under @thm:drmc-rwm-geometric.

::: proposition prop:drmc-poisson-solution (Solution of the Poisson equation) {lean="none: not in Mathlib; stated for a kernel in the planned Math3/C13/Ch08Drift.lean"}
Let $P$ satisfy the geometric drift condition with $V$, $\gamma \in (0, 1)$ and $K > 0$, and let every level set $\{V \le R\}$, $R > 0$, be $(m_R, \varepsilon_R, \nu_R)$-small for some $m_R \ge 1$, $\varepsilon_R > 0$ and $\nu_R$. Let $\pi$ be the invariant probability, let $0 < \theta \le 1$, and let $f$ be measurable with $|f| \le c(1 + V^\theta)$ for a constant $c \ge 0$.

1. The series $g = \sum_{n \ge 0} P^n \bar f$ converges absolutely at every point, and there is a constant $c'$ with $\sum_{n \ge 0} |P^n \bar f| \le c'(1 + V^\theta)$. In particular $|g| \le c'(1 + V^\theta)$.
2. The function $g$ solves @eq:drmc-poisson, and $\pi(g) = 0$.
3. If $g'$ is a second solution with $|g'| \le c''(1 + V^\theta)$, then $g' - g$ is constant.
4. If $\theta \le 1/2$, then $\pi(g^2) < \infty$, and
$$ \pi\bigl( g^2 - (Pg)^2 \bigr) = 2\pi(\bar f g) - \pi(\bar f^2) = \pi(\bar f^2) + 2 \sum_{n \ge 1} \pi(\bar f \, P^n \bar f) , $$ {#eq:drmc-variance-series}
where the series converges absolutely.
:::

The case $\theta = 1/2$ gives $\pi(g^2) < \infty$, which the martingale of Section 8.8 needs. The case $\theta = 1/4$ gives $\pi(g^4) < \infty$, which its Lindeberg condition needs.

::: proof
*A drift for $W = V^\theta$.* By @prop:drmc-sqrt-drift, $PW \le \gamma^\theta W + K^\theta$, with $0 < \gamma^\theta < 1$ and $K^\theta > 0$. Fix $R_W > 2K^\theta/(1 - \gamma^\theta)$. The level set $\{W \le R_W\}$ is $\{V \le R_W^{1/\theta}\}$, which is small by hypothesis. So @cor:drmc-m-step applies to $W$. It gives $\beta > 0$, $m \ge 1$, $\bar\alpha_m < 1$ and the unique invariant probability, which is $\pi$, with $\pi(W) \le K^\theta/(1 - \gamma^\theta)$. Here $\|\cdot\|_\beta$ is the weighted norm with the weight $1 + \beta W$.

*Part 1.* Since $\pi(|f|) \le c(1 + \pi(W)) < \infty$, $\bar f$ is defined. With $k = \max(1, 1/\beta)$ we have $1 + W \le k(1 + \beta W)$, so $|\bar f| \le c(1 + W) + c(1 + \pi(W)) \le c(2 + \pi(W)) k (1 + \beta W)$, that is, $\|\bar f\|_\beta \le a = c(2 + \pi(W)) k$. Since $\pi(\bar f) = 0$, @cor:drmc-m-step gives
$$ |P^n \bar f(x)| \le A \, a \, \bar\alpha_m^{\lfloor n/m \rfloor} (1 + \beta W(x)) , \qquad A = (1 + \beta K^\theta)^{m-1} (2 + \beta\pi(W)) . $$
Each value of $\lfloor n/m \rfloor$ occurs $m$ times, so $\sum_{n \ge 0} \bar\alpha_m^{\lfloor n/m \rfloor} = m/(1 - \bar\alpha_m)$. Hence $\sum_n |P^n \bar f| \le c'(1 + W)$ with $c' = A a m \max(1, \beta)/(1 - \bar\alpha_m)$. Each $P^n \bar f$ is measurable: for $\varphi \ge 0$ measurable, $P\varphi = \lim_M P(\varphi \wedge M)$ by monotone convergence, and each $P(\varphi \wedge M)$ is measurable by @prop:mkv-kernel-compose. So $g$ is measurable, as a pointwise limit of measurable functions.

*Part 2.* Fix $x$. The partial sums of $\sum_n P^n \bar f(y)$ are bounded by $c'(1 + W(y))$, and $PW(x) < \infty$. By dominated convergence under $P(x, \cdot)$,
$$ Pg(x) = \sum_{n \ge 0} P(P^n \bar f)(x) = \sum_{n \ge 1} P^n \bar f(x) = g(x) - \bar f(x) . $$
Here $P(P^n \bar f) = P^{n+1} \bar f$ by @prop:mkv-kernel-compose, applied to the positive and negative parts through the same limit in $M$. In the same way, $\pi(W) < \infty$ and $\pi P^n = \pi$ give $\pi(g) = \sum_n \pi(P^n \bar f) = \sum_n \pi(\bar f) = 0$. Also $P|g| \le c'(1 + PW) < \infty$.

*Part 3.* Let $h = g' - g$. Then $h - Ph = 0$, so $h = P^n h$ for all $n$, and $|h| \le (c' + c'')(1 + W)$, so $\|h\|_\beta < \infty$. By @cor:drmc-m-step, $|P^n h(x) - \pi(h)| \to 0$ for every $x$. Hence $h(x) = \pi(h)$ for every $x$.

*Part 4.* Let $\theta \le 1/2$. Then $W^2 = V^{2\theta} \le 1 + V$, and $\pi(V) < \infty$ by @cor:drmc-m-step. So $(1 + W)^2 \le 2 + 2W^2$ is $\pi$-integrable, and so are $g^2$, $\bar f^2$ and $|\bar f| \sum_n |P^n \bar f|$. From $Pg = g - \bar f$ we get $(Pg)^2 = g^2 - 2\bar f g + \bar f^2$, which is the first equality. For the second, dominated convergence under $\pi$ gives $\pi(\bar f g) = \sum_{n \ge 0} \pi(\bar f P^n \bar f)$, with absolute convergence, and the term $n = 0$ is $\pi(\bar f^2)$.
:::

Under $\mathbb{P}_\pi$, $\pi(\bar f P^n \bar f) = \operatorname{Cov}(f(X_0), f(X_n))$, since $\mathbb{E}_\pi[\bar f(X_0) \bar f(X_n)] = \mathbb{E}_\pi[\bar f(X_0) P^n \bar f(X_0)]$ by Part 3 of @prop:mkv-kernel-compose. So @eq:drmc-variance-series is $\operatorname{Var}_\pi f + 2 \sum_{n \ge 1} \operatorname{Cov}_\pi(f(X_0), f(X_n))$. Section 8.8 shows that this number is the variance in the central limit theorem. @exr:drmc-variance-formula asks for the details, and @exr:drmc-two-state solves the equation for a chain on two states.

## Two examples

*AR(1).* Let $X_{n+1} = \rho X_n + s Z_{n+1}$ with $0 < |\rho| < 1$, and $f(x) = x$. Then $\pi = \mathcal{N}(0, 1)$, $\bar f = f$ and $P^n f(x) = \rho^n x$, so
$$ g(x) = \sum_{n \ge 0} \rho^n x = \frac{x}{1 - \rho} , \qquad g(x) - Pg(x) = \frac{x - \rho x}{1 - \rho} = x . $$
With $V(x) = 1 + x^2$ we have $|f| \le V^{1/2}$, and the level sets are small by @prop:gssc-ar1-small. @eq:drmc-variance-series gives
$$ \pi\bigl( g^2 - (Pg)^2 \bigr) = \frac{2}{1 - \rho} - 1 = \frac{1 + \rho}{1 - \rho} = 1 + 2 \sum_{n \ge 1} \rho^n . $$
For $\rho = 0.9$ this is $19$. The chain average then behaves like an average of $n/19$ independent draws. For $\rho < 0$ the number is below $1$, and the chain average beats independent draws.

*Random walk Metropolis.* For $\pi = \mathcal{N}(0, 1)$, the uniform step on $[-1, 1]$ and $f(x) = x$, there is no closed form. The program replaces $\mathbb{R}$ by a grid of step $0.01$ on $[-7, 7]$, builds the kernel matrix from @eq:mhgs-kernel, and sums $P^n \bar f$ until the terms are below $10^{-12}$. This takes $263$ terms. It gives $g(1) = 7.766$, $g(2) = 18.42$, $g(4) = 49.51$ and $\pi(g^2 - (Pg)^2) = 16.26$. The growth is faster than linear. A heuristic explains it: far out, a step toward $0$ is always accepted and a step outward almost never, so the mean step is $-1/4$. From $x$ the chain needs about $4x$ steps to come back, and on the way it collects about $4x \cdot x/2 = 2x^2$. Near $0$ outward steps are often accepted, the mean step is closer to $0$, and the chain collects more; so $g(4) = 49.51$ exceeds $2 \cdot 4^2 = 32$. @fig:drmc-poisson shows both solutions.

::: figure fig:drmc-poisson {fig=c13-drmc-poisson width=0.85}
The solution $g$ of the Poisson equation for $f(x) = x$. Dashed: AR(1) with $\rho = 0.9$, where $g(x) = 10x$. Solid: random walk Metropolis on $\mathcal{N}(0, 1)$ with the uniform step on $[-1, 1]$, computed on a grid of step $0.01$ on $[-7, 7]$. Dotted: the partial sums $\sum_{n < N} P^n f$ of the second chain for $N = 5$ and $N = 20$.
:::

::: check chk:drmc-poisson

1. For the AR(1) chain and $f(x) = x^2$, show that $g(x) = (x^2 - 1)/(1 - \rho^2)$ solves the Poisson equation.
2. Why is $\theta \le 1/2$ needed in Part 4 of @prop:drmc-poisson-solution?
3. Where does the proof use that every level set of $V$ is small, and not only one?
:::
