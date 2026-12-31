---
title: Doeblin's theorem
---

The ergodic theorem controls averages along a path. It says nothing about the law of $X_n$ itself. When the minorization holds on the whole space, the coins of @sec:gssc-splitting give much more: the law of $X_n$ converges to $\pi$ at a geometric rate, from every start, with an explicit constant.

::: definition def:gssc-doeblin-condition (Doeblin's condition) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
A Markov kernel $P$ on $(E, \mathcal{E})$ satisfies **Doeblin's condition** if there are $m \ge 1$, $\varepsilon \in (0, 1]$ and a probability $\nu$ with
$$ P^m(x, B) \ge \varepsilon \, \nu(B) \quad \text{for all } x \in E \text{ and } B \in \mathcal{E} . $$ {#eq:gssc-doeblin}
:::

So the whole space is a small set. The AR(1) chain does not satisfy the condition. Take $a$ with $\nu([-a, a]) > 0$; for each fixed $m$, $P^m(x, [-a, a]) \to 0$ as $|x| \to \infty$ (@exr:gssc-ar1-two-step).

On a general space we take the supremum over $B \in \mathcal{E}$ in @def:total-variation: $d_{TV}(\mu, \mu') = \sup_{B \in \mathcal{E}} |\mu(B) - \mu'(B)|$. We need two facts. First, let $(X, X')$ be random elements of $E$ with the laws $\mu$ and $\mu'$, and let $X = X'$ on an event $G$. The proof of @lem:coupling-inequality, with $G^c$ in place of $\{X \ne X'\}$, gives
$$ d_{TV}(\mu, \mu') \le \mathbb{P}(G^c) . $$ {#eq:gssc-coupling}
Second, for measurable $h$ with $0 \le h \le 1$, write $h = \int_0^1 \mathbf{1}_{\{h > t\}} \, dt$. By Fubini's theorem $\mu(h) - \mu'(h) = \int_0^1 (\mu - \mu')(\{h > t\}) \, dt$, so
$$ |\mu(h) - \mu'(h)| \le d_{TV}(\mu, \mu') . $$ {#eq:gssc-tv-functions}

::: theorem thm:gssc-doeblin (Doeblin's theorem) {lean="none: Mathlib has no convergence theorem for Markov kernels"}
Let $P$ satisfy @eq:gssc-doeblin. Then $P$ has a unique invariant probability $\pi$, and for every law $\mu$ on $E$ and every $n \ge 0$,
$$ d_{TV}(\mu P^n, \pi) \le (1 - \varepsilon)^{\lfloor n/m \rfloor} . $$ {#eq:gssc-doeblin-rate}
:::

::: proof
*Step 1: the case $m = 1$ and two starts.* If @eq:gssc-doeblin holds with $\varepsilon$, it holds with each $\varepsilon' \in (0, \varepsilon)$, and the bound for all such $\varepsilon'$ gives the bound for $\varepsilon$. So let $\varepsilon < 1$, and let $R$ be the residual kernel of @sec:gssc-splitting with $C = E$, so that $P(x, \cdot) = \varepsilon \nu + (1 - \varepsilon) R(x, \cdot)$ for all $x$. On $\bar{E} = E \times E \times \{0, 1\}$ define the kernel $K$ as follows. From $(x, x', 0)$, with the probability $\varepsilon$ draw $z$ from $\nu$ and move to $(z, z, 1)$; with the probability $1 - \varepsilon$ draw $z$ from $R(x, \cdot)$ and $z'$ from $R(x', \cdot)$ independently, and move to $(z, z', 0)$. From $(x, x', 1)$, draw $z$ from $P(x, \cdot)$ and move to $(z, z, 1)$. For a rectangle $B = A \times A' \times \{d\}$ the map $\bar{x} \mapsto K(\bar{x}, B)$ is a sum of products of measurable maps. The sets $B$ for which it is measurable form a λ-system, so $K$ is a Markov kernel. By @thm:mkv-ionescu-tulcea there is a chain $(X_n, X'_n, D_n)$ with the kernel $K$ and the initial law $\mu \otimes \mu' \otimes \delta_0$.

The flag $D_n$ becomes $1$ only with a move to a point $(z, z, 1)$, and then it stays $1$ with equal coordinates. So $X_n = X'_n$ on $\{D_n = 1\}$. For a bounded measurable $h$ on $E$, the mean of $h(z)$ under $K((x, x', 0), \cdot)$ is $\varepsilon \nu(h) + (1 - \varepsilon) Rh(x) = Ph(x)$, and under $K((x, x, 1), \cdot)$ it is $Ph(x)$. Hence $\mathbb{E}[h(X_{n+1}) \mid \bar{\mathcal{F}}_n] = Ph(X_n)$, and the induction in the proof of Part 1 of @thm:gssc-nummelin-split shows that $(X_n)$ is a $P$-chain from $\mu$. By symmetry, and since $X_n = X'_n$ on $\{D_n = 1\}$, $(X'_n)$ is a $P$-chain from $\mu'$. From a point with the flag $0$ the flag stays $0$ with the probability $1 - \varepsilon$, so $\mathbb{P}(D_n = 0) = (1 - \varepsilon)^n$. Now @eq:gssc-coupling with $G = \{D_n = 1\}$ gives
$$ d_{TV}(\mu P^n, \mu' P^n) \le (1 - \varepsilon)^n . $$ {#eq:gssc-two-starts}

*Step 2: general $m$.* The kernel $P^m$ satisfies the case $m = 1$. Write $n = km + r$ with $k = \lfloor n/m \rfloor$ and $0 \le r < m$. Apply @eq:gssc-two-starts for $P^m$ and $k$ steps to the laws $\mu P^r$ and $\mu' P^r$:
$$ d_{TV}(\mu P^n, \mu' P^n) \le (1 - \varepsilon)^{\lfloor n/m \rfloor} \quad \text{for all laws } \mu, \mu' . $$ {#eq:gssc-two-starts-m}

*Step 3: the limit.* Fix a law $\mu$ and let $\delta_n = (1 - \varepsilon)^{\lfloor n/m \rfloor}$. With $\mu' = \mu P^j$, @eq:gssc-two-starts-m gives $|\mu P^n(B) - \mu P^{n+j}(B)| \le \delta_n$ for all $j$ and $B$. So $\pi(B) = \lim_n \mu P^n(B)$ exists, and $|\mu P^n(B) - \pi(B)| \le \delta_n$ for all $B$. The set function $\pi$ is finitely additive with $\pi(E) = 1$. For disjoint $B_1, B_2, \ldots$ with the union $B$, let $U_k = \bigcup_{i > k} B_i$. Then $0 \le \pi(U_k) \le \mu P^n(U_k) + \delta_n$ for each $n$. Choose $n$ with $\delta_n$ small, and then $k$ large: $\mu P^n(U_k) \to 0$ since $\mu P^n$ is a measure. So $\pi(B) = \sum_i \pi(B_i)$, and $\pi$ is a probability with $d_{TV}(\mu P^n, \pi) \le \delta_n$.

*Step 4: invariance and uniqueness.* For $B \in \mathcal{E}$, the function $h = P(\cdot, B)$ takes values in $[0, 1]$. By @eq:gssc-tv-functions, $|\pi P(B) - \mu P^{n+1}(B)| = |\pi(h) - \mu P^n(h)| \le \delta_n$. Let $n \to \infty$: $\pi P(B) = \pi(B)$. If $\pi'$ is another invariant probability, then $d_{TV}(\pi', \pi) = d_{TV}(\pi' P^n, \pi P^n) \le \delta_n \to 0$ by @eq:gssc-two-starts-m. Finally, for every $\mu$, $d_{TV}(\mu P^n, \pi) = d_{TV}(\mu P^n, \pi P^n) \le \delta_n$.
:::

The constant does not depend on the start: the coupling ignores where the two copies are, and waits for a coin. The meeting time $T = \min\{n : D_n = 1\}$ is geometric, $\mathbb{P}(T > n) = (1 - \varepsilon)^n$. A small $\varepsilon$ gives a weak bound, and on a large space the best $\varepsilon$ is often tiny. Chapter 8 returns to such bounds for the samplers of Chapter 7.

## A chain on the unit interval

Let $E = [0, 1]$ and
$$ P(x, dy) = \frac{1 + xy}{1 + x/2} \, dy , \qquad x, y \in [0, 1] . $$
The density $p(x, y)$ is positive and has the integral $1$ in $y$. For fixed $y$, its derivative in $x$ is $(y - \frac12)/(1 + x/2)^2$. So its infimum over $x$ is $p(1, y) = \frac23 (1 + y)$ for $y < \frac12$ and $p(0, y) = 1$ for $y \ge \frac12$. Call this infimum $g$. Its integral is
$$ \varepsilon = \int_0^{1/2} \tfrac23 (1 + y) \, dy + \tfrac12 = \tfrac{5}{12} + \tfrac{6}{12} = \tfrac{11}{12} , $$
and @eq:gssc-doeblin holds with $m = 1$ and $\nu = g/\varepsilon$. The density $\pi(y) = (4 + 2y)/5$ is invariant: $\pi(x) p(x, y) = \frac45 (1 + xy)$, and its integral over $x$ is $\frac45 (1 + y/2) = \pi(y)$. @thm:gssc-doeblin gives $d_{TV}(P^n(x, \cdot), \pi) \le 12^{-n}$ for every $x$.

Here the distance can be computed exactly. For laws with densities $p$ and $q$, $d_{TV} = \int (p - q)^+ \, dy$, the supremum being attained at $B = \{p > q\}$. The density of $\mu P$ is $A + By$ with $A = \int \mu(dx)/(1 + x/2)$ and $B = \int x \, \mu(dx)/(1 + x/2)$. So the density of $P^n(x, \cdot)$ is linear in $y$, and the coefficients move by a symmetric $2 \times 2$ matrix with the eigenvalues $1$ and $\lambda_2 = 10 \log(3/2) - 4 = 0.05465$. The difference $p_n - \pi$ is linear with the integral $0$, and it lies along the second eigenvector. Hence $d_{TV}(P^n(x, \cdot), \pi) = \lambda_2^{n-1} \, d_{TV}(P(x, \cdot), \pi)$, with $d_{TV}(P(0, \cdot), \pi) = \frac{1}{20}$ and $d_{TV}(P(1, \cdot), \pi) = \frac{1}{30}$. The program gives:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $d_{TV}(P^n(0, \cdot), \pi)$ | $0.05$ | $2.733 \cdot 10^{-3}$ | $1.493 \cdot 10^{-4}$ | $8.161 \cdot 10^{-6}$ | $4.460 \cdot 10^{-7}$ |
| bound $12^{-n}$ | $0.0833$ | $6.944 \cdot 10^{-3}$ | $5.787 \cdot 10^{-4}$ | $4.823 \cdot 10^{-5}$ | $4.019 \cdot 10^{-6}$ |

The true rate $0.05465$ is better than the rate $1/12 = 0.0833$ of the bound. The bound for two starts is sharp at $n = 1$: the densities of $P(0, \cdot)$ and $P(1, \cdot)$ are $1$ and $(1 + y)/(3/2)$, so $d_{TV}(P(0, \cdot), P(1, \cdot)) = \int_0^{1/2} \frac{1/2 - y}{3/2} \, dy = 1/12 = 1 - \varepsilon$. @fig:gssc-doeblin shows one coupled pair and the two rates.

::: figure fig:gssc-doeblin {fig=c13-gssc-doeblin width=0.95}
(a) Two copies of the chain on $[0, 1]$ from $0$ and from $1$, drawn given that the first three coins come up tails, an event of the probability $12^{-3}$. Up to the time $3$ each copy moves by its own residual kernel. The fourth coin comes up heads, so at the time $4$ both copies take one draw from $\nu$, and then they move together. (b) The exact $d_{TV}(P^n(0, \cdot), \pi)$ and the bound $12^{-n}$, on a logarithmic scale.
:::

::: check chk:gssc-doeblin

1. Which step of the proof of @thm:gssc-doeblin fails for the AR(1) chain?
2. Let $P(x, \cdot) = \nu$ for all $x$. What are $\varepsilon$, $\pi$, and $d_{TV}(\mu P^n, \pi)$ for $n \ge 1$?
3. Why does the proof use the flag $D_n$ in place of the event $\{X_n = X'_n\}$?
:::
