---
title: Convergence in distribution
---

The central limit theorem is a statement about convergence in distribution (@def:convergence-in-distribution). Recall the definition: $X_n \xrightarrow{d} X$ when $F_{X_n}(x) \to F_X(x)$ at each point $x$ where $F_X$ is continuous. The variables need not live on one probability space, since only their distribution functions enter. This section collects the facts about this mode of convergence that the rest of the chapter uses.

## Why only the points of continuity

The constants $X_n = \frac1n$ converge to 0, but $F_{X_n}(0) = 0$ for each $n$, while the limit has $F(0) = 1$. A sequence of distribution functions can converge at each point except at the jumps of the limit, and the definition must allow this. For the central limit theorem, the limit $\Phi$ is continuous, so the condition holds at every $x$. But the laws of the $Z_n$ can have jumps of their own, as for sums of coin tosses. The next example has a discrete sequence with a continuous limit.

::: example ex:clt-geometric-exponential (Geometric waiting times become exponential)
Let $\lambda > 0$. For $n > \lambda$, let $G_n$ be geometric with the success probability $p_n = \frac{\lambda}{n}$ (@def:geometric), so $\mathbb{P}(G_n > k) = (1 - p_n)^k$ for $k = 0, 1, 2, \ldots$. Think of a trial in each time step of length $\frac1n$. The waiting time in real time is $T_n = \frac{G_n}{n}$. For $x \ge 0$,
$$ \mathbb{P}(T_n > x) = \mathbb{P}(G_n > nx) = \Big(1 - \frac{\lambda}{n}\Big)^{\lfloor nx \rfloor} . $$
The exponent is $nx - \theta$ with $0 \le \theta < 1$. The factor $(1 - \frac{\lambda}{n})^{-\theta}$ tends to 1, and $(1 - \frac{\lambda}{n})^{nx} \to e^{-\lambda x}$ by @prop:elem-exp-limit. So $\mathbb{P}(T_n \le x) \to 1 - e^{-\lambda x}$ for each $x$, and $T_n$ converges in distribution to an exponential variable with the rate $\lambda$ (@prop:exponential-geometric-limit). Each $T_n$ is discrete, but the limit has a density.
:::

::: example ex:clt-maximum (The largest of many waiting times)
Let $X_1, X_2, \ldots$ be i.i.d. exponential with the rate 1, and let $M_n = \max(X_1, \ldots, X_n)$. The maximum is at most $x$ when each $X_i$ is, so $\mathbb{P}(M_n \le x) = (1 - e^{-x})^n$ for $x \ge 0$. The maximum grows like $\ln n$. Shift it: for each real $x$ and each $n > e^{-x}$,
$$ \mathbb{P}(M_n - \ln n \le x) = \Big(1 - \frac{e^{-x}}{n}\Big)^n \to \exp(-e^{-x}) . $$
The limit $G(x) = \exp(-e^{-x})$ is continuous and increases from 0 to 1, so it is a distribution function. It is the **Gumbel law**. Here the correct centring is $\ln n$, and no scaling is necessary. The sum of the $X_i$ needs the centring $n$ and the scaling $\sqrt n$. Each problem has its own normalization, and the limit law depends on it.
:::

## Uniform convergence

Pointwise convergence of functions is often weak. For distribution functions with a continuous limit, it is automatically uniform. Pólya proved this in 1920, in the paper that gave the central limit theorem its name [@polya1920].

::: proposition prop:clt-polya (Pólya's theorem)
Let $F_1, F_2, \ldots$ and $F$ be distribution functions. Suppose that $F$ is continuous and that $F_n(x) \to F(x)$ for each real $x$. Then
$$ \sup_{x \in \mathbb{R}} |F_n(x) - F(x)| \to 0 . $$
:::

::: proof
Let $k \ge 1$ be an integer. Since $F$ is continuous and increases from 0 to 1, the intermediate value theorem (@thm:intermediate-value) gives points $x_1 \le x_2 \le \cdots \le x_{k-1}$ with $F(x_j) = \frac{j}{k}$. Put $x_0 = -\infty$ and $x_k = +\infty$, with the conventions $F_n(-\infty) = F(-\infty) = 0$ and $F_n(+\infty) = F(+\infty) = 1$.

Each real $x$ lies in an interval $[x_j, x_{j+1}]$. Both $F_n$ and $F$ increase, so
$$ F_n(x) - F(x) \le F_n(x_{j+1}) - F(x_j) = F_n(x_{j+1}) - F(x_{j+1}) + \frac1k , $$
$$ F_n(x) - F(x) \ge F_n(x_j) - F(x_{j+1}) = F_n(x_j) - F(x_j) - \frac1k . $$
Let $m_n = \max_{0 \le j \le k} |F_n(x_j) - F(x_j)|$. The two lines give $|F_n(x) - F(x)| \le m_n + \frac1k$ for each $x$. The maximum $m_n$ is over a finite set of points, and each term tends to 0, so $m_n \to 0$. Thus $\sup_x |F_n(x) - F(x)| \le \frac2k$ for all large $n$. Since $k$ is arbitrary, the supremum tends to 0.
:::

::: lean prop:clt-polya
:::

For the central limit theorem, this means that $|\mathbb{P}(Z_n \le x) - \Phi(x)|$ becomes small for all $x$ at once. So $\mathbb{P}(a < Z_n \le b) \to \Phi(b) - \Phi(a)$ even when $a$ and $b$ change with $n$. The normal approximation @eq:clt-approx uses this. @sec:clt-berry-esseen gives a rate for the supremum.

@fig:clt-cdf shows the supremum for sums of coin tosses. The staircase is far from $\Phi$ at its jumps. The largest jump is at 0, where $\mathbb{P}(S_n = 0) \approx \sqrt{\frac{2}{\pi n}}$ for an even $n$. Thus the distance is at least about $\frac{0.4}{\sqrt n}$, and it cannot decrease faster than $\frac{1}{\sqrt n}$.

::: figure fig:clt-cdf {fig=p1-clt-cdf width=1}
The distribution function of $Z_n = \frac{S_n}{\sqrt n}$, where $S_n$ is a sum of $n$ independent signs $\pm 1$ with the probabilities $\frac12$, for $n = 4, 16, 64$, with $\Phi$ (dashed). The largest distances to $\Phi$ are $0.1875$, $0.098$ and $0.050$. Each one is at the jump at 0, and it is half of that jump, $\frac12 \mathbb{P}(S_n = 0)$.
:::

## Affine changes

We often know the limit of one sequence and want the limit of a rescaled one. For example, the theorem for $Z_n$ gives the law of $\overline{X}_n$ for large $n$, and @sec:clt-general uses a rescaling with a factor that changes with $n$. The rule is the one we expect, with one fact about distribution functions in the proof.

A distribution function $F$ has at most countably many jumps. Indeed, the jumps are disjoint parts of $[0, 1]$, so for each $k$ at most $k$ of them have a size larger than $\frac1k$. Thus the points of continuity of $F$ are dense: each interval contains one.

::: proposition prop:clt-affine (Affine changes keep convergence in distribution)
Let $Z_n \xrightarrow{d} Z$. Let $a_n \to a$ and $b_n \to b$ be real numbers with $a_n > 0$ and $a > 0$. Then $a_n Z_n + b_n \xrightarrow{d} aZ + b$.
:::

::: proof
Let $F_n$ and $F$ be the distribution functions of $Z_n$ and $Z$. Then $\mathbb{P}(a_n Z_n + b_n \le y) = F_n(y_n)$ with $y_n = \frac{y - b_n}{a_n}$, and $\mathbb{P}(aZ + b \le y) = F(x)$ with $x = \frac{y - b}{a}$. Let $y$ be a point of continuity of the second function, so $F$ is continuous at $x$. Let $\varepsilon > 0$.

Since $F$ is continuous at $x$, and the points of continuity of $F$ are dense, there are points $x' < x < x''$ of continuity of $F$ with $F(x'') - F(x') < \varepsilon$. We have $y_n \to x$, so $x' < y_n < x''$ for all large $n$. Since $F_n$ increases,
$$ F_n(x') \le F_n(y_n) \le F_n(x'') . $$
The left side tends to $F(x') > F(x) - \varepsilon$, and the right side tends to $F(x'') < F(x) + \varepsilon$. So $|F_n(y_n) - F(x)| < 2\varepsilon$ for all large $n$.
:::

::: lean prop:clt-affine
:::

With $a_n = \frac{\sigma}{\sqrt n}$ the factor tends to 0, and the proposition does not apply. This is correct: $\overline{X}_n = \mu + \frac{\sigma}{\sqrt n} Z_n$ converges to the constant $\mu$, which is the weak law (@thm:weak-law). The central limit theorem looks at the same error with a magnifying glass of the power $\sqrt n$.

::: pitfall pit:clt-no-density (Convergence of distribution functions is not convergence of densities)
Convergence in distribution says nothing about densities or point probabilities. The sum of coin tosses has no density, and $\mathbb{P}(Z_n = 0) \approx \sqrt{\frac{2}{\pi n}}$ while $\mathbb{P}(Z = 0) = 0$ for the normal limit. A statement about the probabilities of single values needs a local limit theorem, such as the local form of @thm:de-moivre-laplace. Even when each $Z_n$ has a density, the densities need not converge to $\varphi$.
:::

::: check chk:clt-distribution
1. Let $X_n$ be uniform on $\{\frac1n, \frac2n, \ldots, \frac nn\}$. Show that $X_n \xrightarrow{d} U$, with $U$ uniform on $[0, 1]$.
2. Is the convergence in part 1 uniform in $x$? Answer with @prop:clt-polya and with a direct bound.
3. If $Z_n \xrightarrow{d} Z$ with $Z$ standard normal, what is the limit in distribution of $3 - 2Z_n$?
:::
