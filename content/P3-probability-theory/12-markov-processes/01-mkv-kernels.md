---
title: Kernels
---

In the AR(1) chain the next state is $aX_n + \varepsilon_{n+1}$, with noise that is independent of the past. So given $X_0, \ldots, X_n$, the law of $X_{n+1}$ is $\mathcal{N}(aX_n, 1)$, and it depends only on $X_n$. The rule "from $x$, go to a point drawn from $\mathcal{N}(ax, 1)$" is a probability kernel from $\mathbb{R}$ to $\mathbb{R}$ (@def:cexp-kernel). It plays the part of the transition matrix.

::: definition def:mkv-kernel (Markov kernel)
Let $(E, \mathcal{E})$ be a measurable space. A **Markov kernel** on $E$ is a probability kernel $P$ from $E$ to $E$. A sequence $(X_n)_{n \ge 0}$ with values in $E$, adapted to a filtration $(\mathcal{F}_n)$, is a Markov chain with the kernel $P$ if
$$ \mathbb{P}(X_{n+1} \in B \mid \mathcal{F}_n) = P(X_n, B) \quad \text{almost surely, for each } n \ge 0 \text{ and } B \in \mathcal{E} . $$ {#eq:mkv-chain}
The law of $X_0$ is the initial law.
:::

::: lean def:mkv-kernel
:::

On a countable set $S$ with all subsets measurable, a kernel is a transition matrix: $P(x, y) = P(x, \{y\})$, and $P(x, B) = \sum_{y \in B} P(x, y)$. With $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$, @eq:mkv-chain is the Markov property of P1, @def:markov-chain.

A kernel acts on bounded measurable functions $f$ on the right and on laws $\mu$ on the left:
$$ Pf(x) = \int_E f(y) \, P(x, dy) , \qquad \mu P(B) = \int_E P(x, B) \, \mu(dx) . $$
Here $Pf(x)$ is the mean of $f$ after one step from $x$, and $\mu P$ is the law after one step from the law $\mu$. On a countable set these are the column vector $Pf$ and the row vector $\mu P$. Two kernels compose by
$$ PQ(x, B) = \int_E Q(y, B) \, P(x, dy) , $$
a step by $P$ and then a step by $Q$. On a countable set $PQ$ is the matrix product.

::: example ex:mkv-ar1 (The kernel of the AR(1) chain)
For $P(x, \cdot) = \mathcal{N}(ax, 1)$ and $f(y) = y$, $Pf(x) = ax$. For $f(y) = y^2$, $Pf(x) = a^2 x^2 + 1$, the second moment of $\mathcal{N}(ax, 1)$. From $x$, the chain is at $a^n x + \sum_{k=1}^{n} a^{n-k} \varepsilon_k$ after $n$ steps, so
$$ P^n(x, \cdot) = \mathcal{N}\Big( a^n x, \, \frac{1 - a^{2n}}{1 - a^2} \Big) \quad \text{for } a^2 \ne 1 . $$
For $\lvert a \rvert < 1$ this tends to $\pi = \mathcal{N}\big(0, \frac{1}{1 - a^2}\big)$ for each $x$. For $a = 0.5$ the variance of $\pi$ is $\frac43$, the value of the opening table. The law $\pi$ is stationary: if $X_0 \sim \pi$ then $aX_0 + \varepsilon_1$ is normal with the mean $0$ and the variance $\frac{a^2}{1 - a^2} + 1 = \frac{1}{1 - a^2}$. So $\pi P = \pi$.
:::

@fig:mkv-kernel draws this kernel and its powers.

::: figure fig:mkv-kernel {fig=p3-mkv-kernel width=1.0 panels=2}
The kernel of the AR(1) chain with $a = 0.5$. (a) The densities of $P(x, \cdot) = \mathcal{N}(x / 2, 1)$ for $x = -4, -2, 0, 2, 4$. (b) The laws $\delta_3 P^n$ of $X_n$ from $X_0 = 3$, for $n = 1, 2, 4, 8$, with the stationary law $\mathcal{N}(0, \frac43)$ dashed. By $n = 8$ the two curves differ by less than $0.01$.
:::

::: proposition prop:mkv-kernel-compose (Composing kernels)
Let $P$ and $Q$ be Markov kernels on $E$, let $f$ be bounded and measurable, and let $\mu$ be a law on $E$.

1. $Pf$ is bounded and measurable, and $PQ$ is a Markov kernel.
2. $(PQ) f = P(Qf)$, $\mu(PQ) = (\mu P) Q$, and $\int Pf \, d\mu = \int f \, d(\mu P)$.
3. If $(X_n)$ is a Markov chain with the kernel $P$, then $\mathbb{E}[f(X_{n+m}) \mid \mathcal{F}_n] = P^m f(X_n)$ for $m \ge 0$.
:::

::: proof
For part 1, $P\mathbf{1}_B(x) = P(x, B)$ is measurable by the definition of a kernel. By linearity $Pf$ is measurable for each simple $f$. A bounded measurable $f \ge 0$ is an increasing limit of simple functions (N6, @thm:mfn-simple-approx), so $Pf$ is measurable by monotone convergence (N6, @thm:mct-monotone). Write $f = f^+ - f^-$ for the general case. Now $PQ(x, B) = P(Q\mathbf{1}_B)(x)$ is measurable in $x$, and it is countably additive in $B$ by monotone convergence, with $PQ(x, E) = 1$.

For part 2, both sides of each identity are linear in $f$ and pass to increasing limits. So it suffices to check them for $f = \mathbf{1}_B$, where $(PQ)\mathbf{1}_B = P(Q\mathbf{1}_B)$ is the definition of $PQ$. The identity $\int Pf \, d\mu = \int f \, d(\mu P)$ follows in the same way, and with $f = Q(\cdot, B)$ it gives $\mu(PQ) = (\mu P)Q$.

For part 3, @eq:mkv-chain says $\mathbb{E}[\mathbf{1}_B(X_{n+1}) \mid \mathcal{F}_n] = P\mathbf{1}_B(X_n)$. Simple functions and monotone convergence for conditional expectations extend it to $\mathbb{E}[f(X_{n+1}) \mid \mathcal{F}_n] = Pf(X_n)$. Then by the tower rule and induction on $m$,
$$ \mathbb{E}[f(X_{n+m+1}) \mid \mathcal{F}_n] = \mathbb{E}\big[ \mathbb{E}[f(X_{n+m+1}) \mid \mathcal{F}_{n+m}] \bigm| \mathcal{F}_n \big] = \mathbb{E}[Pf(X_{n+m}) \mid \mathcal{F}_n] = P^m (Pf)(X_n) . $$
By part 2, $P^m(Pf) = P^{m+1} f$.
:::

::: lean prop:mkv-kernel-compose
:::

Part 3 with $f = \mathbf{1}_{\{y\}}$ on a countable set gives $\mathbb{P}(X_{n+m} = y \mid X_n = x) = P^m(x, y)$, and $P^{m+k} = P^m P^k$ is the Chapman-Kolmogorov equation (P1, @thm:chapman-kolmogorov). The Go functions `KernelApply`, `MeasureApply` and `Compose` act on a finite set. For the walk with the matrix below and $f = (1, 2, 4)$ they give $Pf = (1.5, 2.25, 3)$ and $P^2 f = P(Pf) = (1.875, 2.25, 2.625)$:
$$ P = \begin{pmatrix} 0.5 & 0.5 & 0 \\ 0.25 & 0.5 & 0.25 \\ 0 & 0.5 & 0.5 \end{pmatrix} , \qquad P^2 = \begin{pmatrix} 0.375 & 0.5 & 0.125 \\ 0.25 & 0.5 & 0.25 \\ 0.125 & 0.5 & 0.375 \end{pmatrix} . $$

::: check chk:mkv-kernels
1. For the AR(1) kernel with $a = 0.5$, find $P^2 f(x)$ for $f(y) = y^2$ in two ways: by applying $P$ twice, and from the law $P^2(x, \cdot)$.
2. For the matrix $P$ above, check that $\pi = (\frac14, \frac12, \frac14)$ satisfies $\pi P = \pi$.
3. Why is the kernel $P(x, \cdot) = \delta_{2x}$ on $\mathbb{R}$ a Markov kernel? What chain does it give?
:::
