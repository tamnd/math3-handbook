---
title: Martingales
---

A fair game needs a record of what the player knows at each time, and a rule that the next fortune has the present fortune as its conditional mean. In this chapter $(\Omega, \mathcal{F}, \mathbb{P})$ is a probability space and the times are $n = 0, 1, 2, \ldots$.

::: definition def:mart-filtration (Filtration)
A **filtration** is a sequence $(\mathcal{F}_n)_{n \ge 0}$ of σ-algebras with $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \cdots \subseteq \mathcal{F}$, and $\mathcal{F}_\infty = \sigma\big(\bigcup_n \mathcal{F}_n\big)$. A process $(X_n)_{n \ge 0}$ is **adapted** when $X_n$ is $\mathcal{F}_n$-measurable for each $n$. The natural filtration of $(X_n)$ is $\mathcal{F}_n^X = \sigma(X_0, \ldots, X_n)$.
:::

::: lean def:mart-filtration
:::

$\mathcal{F}_n$ holds the events known at time $n$, and nothing is forgotten. @fig:mart-filtration shows the natural filtration of three tosses of a coin.

::: figure fig:mart-filtration {fig=p3-mart-filtration width=1.0 panels=2}
The natural filtration of three tosses of a coin. (a) The tree of the tosses: a path from the root to a leaf is an outcome. (b) The partitions of the eight outcomes that generate $\mathcal{F}_0, \ldots, \mathcal{F}_3$. A variable is $\mathcal{F}_k$-measurable when it is constant on each cell of the row $\mathcal{F}_k$, that is, when it depends only on the first $k$ tosses.
:::

::: definition def:mart-martingale (Martingale)
Let $(X_n)$ be adapted to $(\mathcal{F}_n)$, with $\mathbb{E}\lvert X_n \rvert < \infty$ for each $n$. Then $(X_n)$ is a **martingale** if
$$ \mathbb{E}[X_{n+1} \mid \mathcal{F}_n] = X_n \qquad \text{for each } n \ge 0 , $$ {#eq:mart-property}
a **submartingale** if $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] \ge X_n$ for each $n$, and a **supermartingale** if $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] \le X_n$ for each $n$, almost surely.
:::

::: lean def:mart-martingale
:::

$(X_n)$ is a supermartingale exactly when $(-X_n)$ is a submartingale. When we name no filtration, we mean the natural one. On the tree of @fig:mart-filtration, a martingale is a labelling of the nodes in which each label is the average of the labels of its two children.

By the tower rule (@thm:cexp-properties), for a martingale and $m > n$,
$$ \mathbb{E}[X_m \mid \mathcal{F}_n] = \mathbb{E}\big[\mathbb{E}[X_m \mid \mathcal{F}_{m-1}] \bigm| \mathcal{F}_n\big] = \mathbb{E}[X_{m-1} \mid \mathcal{F}_n] = \cdots = X_n , $$
so $\mathbb{E}[X_m] = \mathbb{E}[X_0]$. For a submartingale the same steps give $\mathbb{E}[X_m \mid \mathcal{F}_n] \ge X_n$ and $\mathbb{E}[X_m] \ge \mathbb{E}[X_n]$.

::: proposition prop:mart-examples (Basic martingales)
Let $\xi_1, \xi_2, \ldots$ be independent and integrable, $\mathcal{F}_0 = \{\emptyset, \Omega\}$, $\mathcal{F}_n = \sigma(\xi_1, \ldots, \xi_n)$, and $S_n = \xi_1 + \cdots + \xi_n$ with $S_0 = 0$.

1. Sums: if $\mathbb{E}[\xi_k] = 0$ for each $k$, then $(S_n)$ is a martingale. If $\mathbb{E}[\xi_k] \ge 0$ for each $k$, it is a submartingale.
2. Squares: if $\mathbb{E}[\xi_k] = 0$ and $\operatorname{Var}(\xi_k) = \sigma_k^2 < \infty$, then $S_n^2 - \sum_{k \le n} \sigma_k^2$ is a martingale.
3. Products: if $\xi_k \ge 0$ and $\mathbb{E}[\xi_k] = 1$, then $M_n = \xi_1 \cdots \xi_n$, with $M_0 = 1$, is a martingale.
4. Information: for each filtration $(\mathcal{G}_n)$ and integrable $Y$, $M_n = \mathbb{E}[Y \mid \mathcal{G}_n]$ is a martingale for $(\mathcal{G}_n)$.
:::

::: proof
The processes are adapted. Since $\xi_{n+1}$ is independent of $\mathcal{F}_n$, $\mathbb{E}[g(\xi_{n+1}) \mid \mathcal{F}_n] = \mathbb{E}[g(\xi_{n+1})]$ when $g(\xi_{n+1})$ is integrable (@prop:cexp-independent).

1. $\mathbb{E}[S_{n+1} \mid \mathcal{F}_n] = S_n + \mathbb{E}[\xi_{n+1}]$ by linearity.

2. $S_n \xi_{n+1}$ is integrable by @prop:indep-mean-product. Expand $S_{n+1}^2 = S_n^2 + 2 S_n \xi_{n+1} + \xi_{n+1}^2$. Taking out what is known gives $\mathbb{E}[S_n \xi_{n+1} \mid \mathcal{F}_n] = S_n \mathbb{E}[\xi_{n+1}] = 0$, so $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + \sigma_{n+1}^2$.

3. By independence $\mathbb{E}[M_n] = 1$. Taking out what is known, for the nonnegative product $M_n \xi_{n+1}$, gives $\mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = M_n \mathbb{E}[\xi_{n+1}] = M_n$.

4. $\mathbb{E}\lvert M_n \rvert \le \mathbb{E}\lvert Y \rvert$ by @thm:cexp-properties, and the tower rule gives $\mathbb{E}[M_{n+1} \mid \mathcal{G}_n] = \mathbb{E}[Y \mid \mathcal{G}_n] = M_n$.
:::

::: lean prop:mart-examples
:::

For the fair walk, $S_n$ and $S_n^2 - n$ are martingales. If the $\xi_k$ are i.i.d. with $\varphi(\theta) = \mathbb{E}[e^{\theta \xi_1}] < \infty$, part 3 with the factors $e^{\theta \xi_k} / \varphi(\theta)$ shows that $e^{\theta S_n} / \varphi(\theta)^n$ is a martingale. The dyadic averages of the opening example of Chapter 9 are a martingale of part 4.

::: example ex:mart-polya (Pólya's urn)
An urn holds one red and one blue ball. At each step we draw a ball uniformly, and put it back with one more ball of its colour. After $n$ steps the urn holds $n + 2$ balls, $R_n$ of them red, and $M_n = R_n / (n + 2)$. Given the first $n$ draws, the next one is red with probability $M_n$, so
$$ \mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = \frac{R_n + M_n}{n + 3} = \frac{R_n}{n + 2} = M_n . $$
The increments are dependent. The Go function `Polya` runs $10^5$ urns for $1000$ steps with seed $7$. The fractions $M_{1000}$ have the mean $0.50021$ and the variance $0.08296$, close to the variance $\frac{1}{12}$ of the uniform law on $[0, 1]$ (@exr:mart-polya).
:::

::: proposition prop:mart-convex (Convex functions of martingales)
Let $\varphi \colon \mathbb{R} \to \mathbb{R}$ be convex, and let $(X_n)$ be adapted with $\varphi(X_n)$ integrable for each $n$. If $(X_n)$ is a martingale, or a submartingale and $\varphi$ is nondecreasing, then $(\varphi(X_n))$ is a submartingale. So $\lvert X_n \rvert$, $X_n^+$ and, when each $X_n \in L^2$, $X_n^2$ are submartingales for a martingale $(X_n)$.
:::

::: proof
$\varphi$ is continuous, so $\varphi(X_n)$ is adapted. By @thm:cexp-conditional-jensen, $\mathbb{E}[\varphi(X_{n+1}) \mid \mathcal{F}_n] \ge \varphi\big(\mathbb{E}[X_{n+1} \mid \mathcal{F}_n]\big)$, and the right side is $\varphi(X_n)$ for a martingale, and at least $\varphi(X_n)$ in the second case.
:::

::: lean prop:mart-convex
:::

::: check chk:mart-martingales
1. For the fair walk, is $S_n^3 - 3n S_n$ a martingale? Is $S_n^2$ a martingale, a submartingale or neither?
2. In @fig:mart-filtration, let $X_3$ be the number of heads of a fair coin and $X_k = \mathbb{E}[X_3 \mid \mathcal{F}_k]$. Find $X_2$, $X_1$ and $X_0$.
3. Show that a martingale with $X_n \ge 0$ and $X_0 = 0$ is $0$ almost surely.
:::
