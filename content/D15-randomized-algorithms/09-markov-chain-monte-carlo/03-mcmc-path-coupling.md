---
title: Path coupling
---

The coupling bound of P4 (@thm:mixt-coupling-bound) asks for a coupling of the chain from each pair of states $x, y$. For colourings with many vertices it is hard to write such a coupling for two colourings that differ everywhere. **Path coupling**, due to Bubley and Dyer [@bubleydyer1997], asks for less. It is enough to couple one step from two neighbouring states, if the distance between the states shrinks on average.

Let $H$ be a connected graph with the vertex set $S$, and let $\rho(x, y)$ be the length of a shortest path from $x$ to $y$ in $H$. This is the path metric of $H$. It satisfies the triangle inequality, and $\rho(x, y) \ge 1$ for $x \ne y$. In the examples, $S$ is a set of vectors in $A^V$, and $xy$ is an edge of $H$ if $x$ and $y$ differ at exactly one site. Then $\rho$ is the Hamming distance, the number of sites where $x$ and $y$ differ.

::: theorem thm:mcmc-path-coupling (Path coupling) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Let $P$ be a transition matrix on a finite set $S$. Let $\Omega \subseteq S$ be closed with at least two states, with $P$ irreducible on $\Omega$ and the stationary law $\pi$ there. Let $H$ be a connected graph on $S$ with the path metric $\rho$, and $D = \max_{x, y \in \Omega} \rho(x, y)$. Let $0 < \alpha \le 1$. Suppose that for each edge $xy$ of $H$ there is a coupling $(X_1, Y_1)$ of $P(x, \cdot)$ and $P(y, \cdot)$ with
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \alpha .
$$
Then the chain on $\Omega$ satisfies $d(t) \le D (1 - \alpha)^t \le D e^{-\alpha t}$ for all $t \ge 0$, and
$$
t_{\mathrm{mix}}(\varepsilon)
    \le \Big\lceil \frac{\ln(D/\varepsilon)}{\alpha} \Big\rceil .
$$
:::

The hypothesis is about one step from the two ends of an edge. The edges can join states outside $\Omega$, and @exr:mcmc-outside shows that this freedom is needed for colourings.

::: proof
*Step 1: glue couplings along a path.* Let $x, y \in S$ with $r = \rho(x, y) \ge 1$, and let $x = z_0, z_1, \dots, z_r = y$ be a shortest path in $H$. For $1 \le i \le r$ let $\mu_i$ be the law on $S \times S$ of the coupling for the edge $z_{i-1} z_i$. So $\mu_i$ has the marginals $P(z_{i-1}, \cdot)$ and $P(z_i, \cdot)$. Put $f_1 = \mu_1$ and, for $2 \le k \le r$,
$$
f_k(w_0, \dots, w_k)
    = f_{k-1}(w_0, \dots, w_{k-1}) \,
    \frac{\mu_k(w_{k-1}, w_k)}{P(z_{k-1}, w_{k-1})},
$$
with $f_k = 0$ where the denominator is $0$. We show by induction on $k$ that $f_k \ge 0$, that the sum of $f_k$ over $w_k$ is $f_{k-1}$, and that the sum of $f_k$ over $w_0, \dots, w_{k-1}$ is $P(z_k, w_k)$. For $k = 1$ the last claim holds since $\mu_1$ has the second marginal $P(z_1, \cdot)$.

Let $k \ge 2$. If $P(z_{k-1}, w_{k-1}) = 0$, then $f_k = 0$, and $f_{k-1} = 0$ at this $w_{k-1}$, because $f_{k-1} \ge 0$ has the sum $P(z_{k-1}, w_{k-1}) = 0$ over $w_0, \dots, w_{k-2}$. If $P(z_{k-1}, w_{k-1}) > 0$, then the sum of $\mu_k(w_{k-1}, w_k)$ over $w_k$ is $P(z_{k-1}, w_{k-1})$, the first marginal, so the sum of $f_k$ over $w_k$ is $f_{k-1}$. Next, sum first over $w_0, \dots, w_{k-2}$ and then over $w_{k-1}$. The first sum gives $P(z_{k-1}, w_{k-1})$, so
$$
\sum_{w_0, \dots, w_{k-1}} f_k
    = \sum_{w_{k-1} \,:\, P(z_{k-1}, w_{k-1}) > 0} \mu_k(w_{k-1}, w_k)
    = P(z_k, w_k).
$$
Here we may drop the condition on $w_{k-1}$, since $\mu_k(w, \cdot) = 0$ where $P(z_{k-1}, w) = 0$.

So $f_r$ is the law of a vector $(W_0, \dots, W_r)$. Fix $i \ge 2$. Summing $f_r$ over $w_r, \dots, w_{i+1}$ gives $f_i$. Summing $f_i$ over $w_0, \dots, w_{i-2}$ gives $P(z_{i-1}, w_{i-1}) \, \mu_i(w_{i-1}, w_i) / P(z_{i-1}, w_{i-1})$. So the pair $(W_{i-1}, W_i)$ has the law $\mu_i$, also where the denominator is $0$, since both sides are $0$ there. For $i = 1$ this is clear (@fig:mcmc-path). So $W_0$ has the law $P(x, \cdot)$, $W_r$ has the law $P(y, \cdot)$, and by the triangle inequality
$$
\mathbb{E} \rho(W_0, W_r)
    \le \sum_{i = 1}^{r} \mathbb{E} \rho(W_{i-1}, W_i) \le r (1 - \alpha)
    = (1 - \alpha) \rho(x, y).
$$
For $x = y$ put $W_0 = W_r$ with the law $P(x, \cdot)$. In each case let $\kappa_{x, y}$ be the law of $(W_0, W_r)$.

*Step 2: a coupled chain.* Let $(X_t, Y_t)$ be the Markov chain on $S \times S$ that moves from $(x', y')$ with the law $\kappa_{x', y'}$, from $X_0 = x$ and $Y_0 = y$. Given the past, $X_{t+1}$ has the law $P(X_t, \cdot)$, the first marginal of $\kappa_{X_t, Y_t}$. So $(X_t)$ is a chain with the matrix $P$, and so is $(Y_t)$. If $X_t = Y_t$, then $X_{t+1} = Y_{t+1}$. By Step 1,
$$
\mathbb{E}[\rho(X_{t+1}, Y_{t+1}) \mid X_t, Y_t]
    \le (1 - \alpha) \rho(X_t, Y_t).
$$

*Step 3: contraction.* Take the expectation and use induction on $t$. This gives $\mathbb{E} \rho(X_t, Y_t) \le (1 - \alpha)^t \rho(x, y)$.

*Step 4: the bound.* Let $x, y \in \Omega$. As $\Omega$ is closed, both chains stay in $\Omega$, so $(X_t, Y_t)$ is a coupling of the chain on $\Omega$ from $x$ and $y$. The two chains agree from their first meeting on, so $T_{x, y} > t$ exactly when $X_t \ne Y_t$. As $\rho \ge 1$ off the diagonal,
$$
\mathbb{P}(T_{x, y} > t) = \mathbb{P}(X_t \ne Y_t)
    \le \mathbb{E} \rho(X_t, Y_t) \le D (1 - \alpha)^t .
$$
The coupling bound (@thm:mixt-coupling-bound) gives $d(t) \le D (1 - \alpha)^t$, and $1 - \alpha \le e^{-\alpha}$ gives the second bound. If $t \ge \ln(D/\varepsilon)/\alpha$, then $D e^{-\alpha t} \le \varepsilon$.
:::

::: figure fig:mcmc-path {fig=d15-mcmc-path width=0.85}
Step 1 of the proof of @thm:mcmc-path-coupling. The lower row is a shortest path $z_0, \dots, z_r$ from $x$ to $y$ in $H$. The upper row is one step of the glued coupling: $W_i$ has the law $P(z_i, \cdot)$, and each pair $W_{i-1}, W_i$ is at the mean distance at most $1 - \alpha$.
:::

The lazy walk on the hypercube $\{0, 1\}^n$ shows the theorem at work. Let $x$ and $y$ differ only at the coordinate $i$, and let both walks pick the same coordinate and put the same random bit there. If they pick $i$, which has the chance $\frac1n$, they agree. Else they still differ only at $i$. So $\mathbb{E} \rho(X_1, Y_1) = 1 - \frac1n$, and with $\alpha = \frac1n$ and $D = n$ the theorem gives $d(t) \le n (1 - \frac1n)^t$. This is the bound of P4 (@prop:mixt-hypercube), but now from a check on neighbours only.

::: check chk:mcmc-path-coupling

1. Why does the proof need a shortest path from $x$ to $y$, and not any path?
2. In Step 4, why is $\mathbb{P}(X_t \ne Y_t) \le \mathbb{E} \rho(X_t, Y_t)$?
:::
