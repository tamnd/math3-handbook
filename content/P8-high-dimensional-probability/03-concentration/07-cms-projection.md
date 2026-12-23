---
title: A random projection
---

A data set has $N$ points in a space of a very large dimension $n$. Can we map it to a space of a much smaller dimension $m$ so that all distances between the points stay almost the same? A fixed projection can fail badly, since it sends two points that differ by a vector of its kernel to the same point. For a random projection a single distance almost never fails.

First we say what a random subspace is. Let $1 \le m \le n$, and let $P$ be the orthogonal projection to a random subspace of dimension $m$. We say that the law of $P$ is invariant under rotations if $QPQ^{\mathsf T}$ has the same law as $P$ for each orthogonal $n \times n$ matrix $Q$. An example is the span of $m$ independent standard Gaussian vectors $g_1, \ldots, g_m$ of $\mathbb{R}^n$. With probability $1$ they are linearly independent, because the span of fewer than $n$ vectors has the Lebesgue measure $0$. The vectors $Qg_1, \ldots, Qg_m$ have the same joint law, and the projection to their span is $QPQ^{\mathsf T}$.

::: theorem thm:cms-projection (The length of a random projection) {lean="none: Mathlib has no law of a random subspace"}
There is a universal constant $c > 0$ with this property. Let $1 \le m \le n$, and let $P$ be the projection to a random subspace of $\mathbb{R}^n$ of dimension $m$ with a law that is invariant under rotations. Then for each fixed $x \in \mathbb{R}^n$ and each $\varepsilon > 0$
$$ (1 - \varepsilon) \sqrt{\frac mn} \, \lvert x \rvert \le \lvert Px \rvert \le (1 + \varepsilon) \sqrt{\frac mn} \, \lvert x \rvert $$ {#eq:cms-projection}
with a probability of at least $1 - 2e^{-c\varepsilon^2m}$. The constant $c = \frac1{36\pi^2}$ is enough.
:::

The dimension $n$ is not in the bound. The idea is to exchange the roles. A fixed vector and a random subspace are in the same relative position as a random vector and a fixed subspace. The length of the projection of a random point $\theta$ to a fixed subspace is a $1$-Lipschitz function of $\theta$, so @thm:cms-sphere applies.

::: proof
For $x = 0$ the claim is trivial, so by homogeneity we may assume $\lvert x \rvert = 1$. Let $P_0$ be the projection to the first $m$ coordinates.

*A random point and a fixed subspace.* Let $a \ge 0$. For each $\xi \in S^{n-1}$ there is an orthogonal matrix $Q$ with $Qx = \xi$. Since $\lvert P\xi \rvert = \lvert PQx \rvert = \lvert Q^{\mathsf T}PQx \rvert$ and $Q^{\mathsf T}PQ$ has the law of $P$, we get $\mathbb{P}(\lvert Px \rvert \le a) = \mathbb{P}(\lvert P\xi \rvert \le a)$. Take the mean over $\xi$ with the measure $\sigma_{n-1}$ and exchange the integrals (@thm:fub-tonelli):
$$ \mathbb{P}(\lvert Px \rvert \le a) = \mathbb{E} \, \sigma_{n-1}\big( \{ \xi : \lvert P\xi \rvert \le a \} \big) = \sigma_{n-1}\big( \{ \xi : \lvert P_0\xi \rvert \le a \} \big) . $$
For the last step write $P = QP_0Q^{\mathsf T}$ with an orthogonal $Q$, so $\lvert P\xi \rvert = \lvert P_0Q^{\mathsf T}\xi \rvert$. The measure $\sigma_{n-1}$ is invariant under $Q$ (@thm:cvar-polar), so the measure of the set is the same for each value of $P$. Therefore $\lvert Px \rvert$ has the law of $f(\theta) = \lvert P_0\theta \rvert$.

*The mean.* Let $b = \sqrt{m/n}$. Since $\lvert g \rvert$ and $\theta = g/\lvert g \rvert$ are independent, $\mathbb{E} \lvert P_0g \rvert = \mathbb{E} \lvert g \rvert \cdot \mathbb{E} f(\theta)$. Here $P_0g$ is a standard Gaussian vector in $\mathbb{R}^m$. So $\mathbb{E} \lvert P_0g \rvert \ge \sqrt{m - 1}$ (@exr:rvd-variance-half; for $m = 1$ this is trivial), and $\mathbb{E} \lvert g \rvert \le \sqrt n$. This gives a lower bound for $\mathbb{E} f(\theta)$. The upper bound is $(\mathbb{E} f(\theta)^2)^{1/2} = b$. So
$$ 0 \le b - \mathbb{E} f(\theta) \le \frac{\sqrt m - \sqrt{m-1}}{\sqrt n} \le \frac1{\sqrt{mn}} = \frac bm . $$ {#eq:cms-projection-mean}

*The tail.* Let $\varepsilon \ge \frac2m$. If $\lvert f(\theta) - b \rvert > \varepsilon b$, then $\lvert f(\theta) - \mathbb{E} f(\theta) \rvert > \varepsilon b - \frac bm \ge \frac{\varepsilon b}2$. The function $f$ is $1$-Lipschitz, so by @thm:cms-sphere this event has at most the probability
$$ 2 \exp\Big( -\frac{n}{9\pi^2} \cdot \frac{\varepsilon^2}4 \cdot \frac mn \Big) = 2 e^{-\varepsilon^2m/(36\pi^2)} . $$
Let $\varepsilon < \frac2m$. Then $\varepsilon^2m < \frac4m \le 4$, and $2e^{-4/(36\pi^2)} > 1$. So the bound is trivial.
:::

@fig:cms-projection shows the lengths for $n = 1{,}000$ and three values of $m$. The relative error is close to $1/\sqrt{2m}$, as for the length of a Gaussian vector in $\mathbb{R}^m$, when $m$ is small against $n$.

::: figure fig:cms-projection {fig=p8-cms-projection width=0.85}
The lengths $\sqrt{n/m} \, \lvert Px \rvert$ for a unit vector $x$ in dimension $n = 1{,}000$ and $m = 10$, $50$ and $250$: histograms of $20{,}000$ values each. Their standard deviations are $0.220$, $0.097$ and $0.039$.
:::

## All distances at once

For $N$ points there are $\frac12 N(N - 1)$ distances. The probability of a failure is exponentially small in $m$. So the union bound allows exponentially many points.

::: corollary cor:cms-few-dimensions (Few dimensions are enough) {lean="none: it follows from the theorem on random projections"}
There is a universal constant $C$ with this property. Let $x_1, \ldots, x_N \in \mathbb{R}^n$ with $N \ge 2$, let $0 < \varepsilon < 1$, and let $m$ be an integer with
$$ C \varepsilon^{-2} \log N \le m \le n . $$ {#eq:cms-dimension}
Let $P$ be as in @thm:cms-projection, and $A = \sqrt{n/m} \, P$. With a probability of at least $1 - \frac1N$ we have
$$ (1 - \varepsilon) \lvert x_i - x_j \rvert \le \lvert Ax_i - Ax_j \rvert \le (1 + \varepsilon) \lvert x_i - x_j \rvert \qquad \text{for all } i, j . $$ {#eq:cms-distances}
:::

::: proof
Apply @thm:cms-projection to each of the vectors $x_i - x_j$ with $i < j$. One of the bounds fails with at most the probability $\frac{N(N-1)}2 \cdot 2e^{-c\varepsilon^2m} \le N^2e^{-c\varepsilon^2m}$. This is at most $\frac1N$ if $c\varepsilon^2m \ge 3 \log N$, so $C = 3/c$ is enough.
:::

The image of $A$ is a subspace of dimension $m$, so we can write the images with $m$ coordinates. The dimension $m$ does not depend on $n$. It is enough that $m$ has the order $\varepsilon^{-2} \log N$, and the constant is universal.

::: example ex:cms-million (A million points)
Let $N = 10^6$ and $\varepsilon = \frac1{10}$. Then $\varepsilon^{-2} \log N = 1{,}382$. The order of $m$ is a few thousand to a few ten thousand, for points in any dimension $n$. The constant $C = 108\pi^2 = 1{,}066$ of our proof is too large to be useful, since it gives $m = 1.5 \cdot 10^6$.

A direct computation does better. Replace $P$ by an $m \times n$ matrix $G$ with independent standard normal entries. For a unit vector $x$ the vector $Gx$ is a standard Gaussian vector in $\mathbb{R}^m$, and $\lvert Gx \rvert^2$ is a sum of $m$ squares. If $\big\lvert \frac1m \lvert Gx \rvert^2 - 1 \big\rvert \le \varepsilon$, then $\big\lvert \frac1{\sqrt m} \lvert Gx \rvert - 1 \big\rvert \le \varepsilon$. So by @eq:sgv-chi-squared one vector fails with at most the probability $2e^{-\varepsilon^2m/8}$. Then $C = 24$ is enough in @eq:cms-dimension for the matrix $\frac1{\sqrt m} G$, and $m = 33{,}158$.
:::

The matrix does not have to be Gaussian. @exr:cms-signs proves the same for a matrix of independent random signs, which is easier to store.

::: check chk:cms-projection
1. What does @thm:cms-projection say for $m = n$?
2. A fixed set has $N = 1{,}000$ points. The number of points grows to $10^6$. By which factor does the bound for $m$ grow?
3. The corollary holds with a random $A$ for fixed points. Can one matrix $A$ with $m < n$ satisfy @eq:cms-distances for every set of $N$ points?
:::
