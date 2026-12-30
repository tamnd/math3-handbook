---
title: The Azuma-Hoeffding inequality
---

Hoeffding's inequality (P1, @thm:hoeffding) gives a Gaussian tail for a sum of independent bounded terms. The same bound, the **Azuma-Hoeffding inequality**, holds for a martingale with bounded increments, and so for many functions of independent variables that are not sums.

## Martingales with bounded increments

::: proposition prop:mart-azuma (Azuma-Hoeffding inequality) {lean="none: the proof needs the conditional form of the lemma of Hoeffding, which Mathlib does not have and this library has not proved yet"}
1. Let $(M_n)$ be a martingale with $\lvert M_k - M_{k-1} \rvert \le c_k$ for constants $c_k$ and each $k \ge 1$. Then for each $s > 0$,
$$ \mathbb{P}(M_n - M_0 \ge s) \le \exp\Big(-\frac{s^2}{2 \sum_{k=1}^n c_k^2}\Big) , $$ {#eq:mart-azuma}
and the same bound holds for $\mathbb{P}(M_n - M_0 \le -s)$.
2. Bounded differences: let $\xi_1, \ldots, \xi_n$ be independent random variables with values in measurable spaces $E_1, \ldots, E_n$. Let $f \colon E_1 \times \cdots \times E_n \to \mathbb{R}$ be measurable, and let $\lvert f(x) - f(x') \rvert \le c_k$ whenever $x$ and $x'$ differ only in the coordinate $k$. Then $Z = f(\xi_1, \ldots, \xi_n)$ satisfies @eq:mart-azuma with $Z - \mathbb{E}[Z]$ in place of $M_n - M_0$.
:::

::: proof
1. Let $D_k = M_k - M_{k-1}$. First a bound for one step. For $\lvert x \rvert \le c$, write $x$ as the convex combination $\frac{c - x}{2c}(-c) + \frac{c + x}{2c} c$. The convexity of $e^{\theta x}$ gives
$$ e^{\theta x} \le \frac{c - x}{2c} e^{-\theta c} + \frac{c + x}{2c} e^{\theta c} . $$
Put $x = D_k$ and $c = c_k$, and take $\mathbb{E}[\,\cdot \mid \mathcal{F}_{k-1}]$. Since $\mathbb{E}[D_k \mid \mathcal{F}_{k-1}] = 0$, this gives $\mathbb{E}[e^{\theta D_k} \mid \mathcal{F}_{k-1}] \le \cosh(\theta c_k)$. Compare the series term by term: $(2j)! \ge 2^j j!$, so $\cosh y \le e^{y^2/2}$.

Now $M_n - M_0$ is bounded by $\sum_k c_k$, so all the exponentials below are bounded. Taking out what is known,
$$ \mathbb{E}\big[e^{\theta(M_n - M_0)}\big] = \mathbb{E}\big[e^{\theta(M_{n-1} - M_0)} \, \mathbb{E}[e^{\theta D_n} \mid \mathcal{F}_{n-1}]\big] \le e^{\theta^2 c_n^2 / 2} \, \mathbb{E}\big[e^{\theta(M_{n-1} - M_0)}\big] , $$
and by induction $\mathbb{E}[e^{\theta(M_n - M_0)}] \le e^{\theta^2 v / 2}$ with $v = \sum_k c_k^2$. Markov's inequality gives $\mathbb{P}(M_n - M_0 \ge s) \le e^{-\theta s + \theta^2 v/2}$ for each $\theta > 0$, and $\theta = s/v$ gives @eq:mart-azuma. For the lower tail apply this to $-M$.

2. Fix a point $y$. Changing the coordinates of $x$ into those of $y$ one at a time gives $\lvert f(x) - f(y) \rvert \le \sum_k c_k$ for each $x$, so $Z$ is bounded. Let $\mathcal{F}_k = \sigma(\xi_1, \ldots, \xi_k)$ and $M_k = \mathbb{E}[Z \mid \mathcal{F}_k]$, a martingale by part 4 of @prop:mart-examples, with $M_0 = \mathbb{E}[Z]$ and $M_n = Z$. The joint law of $(\xi_1, \ldots, \xi_n)$ is the product of the laws $\mu_j$ of the $\xi_j$ (@prop:indep-product-law). So by Fubini's theorem (N6, @thm:fub-fubini), $M_k = g_k(\xi_1, \ldots, \xi_k)$ with
$$ g_k(x_1, \ldots, x_k) = \int f(x_1, \ldots, x_k, y_{k+1}, \ldots, y_n) \, \mu_{k+1}(dy_{k+1}) \cdots \mu_n(dy_n) . $$
In the same way $M_{k-1} = \int g_k(\xi_1, \ldots, \xi_{k-1}, y) \, \mu_k(dy)$. The two values of $g_k$ at points that differ only in the coordinate $k$ differ by at most $c_k$, so $\lvert M_k - M_{k-1} \rvert \le c_k$. Part 1 ends the proof.
:::

For independent sums, part 1 is P1, @thm:hoeffding for ranges of length $2c_k$. If each $D_k$ lies in an interval of length $c_k$ with $\mathcal{F}_{k-1}$-measurable ends, Hoeffding's lemma (P1, @lem:lln-hoeffding-lemma) improves the bound to $\exp(-2s^2 / \sum_k c_k^2)$ (@exr:mart-mcdiarmid).

## Empty bins

Throw $m$ balls independently into $n$ bins, each ball uniform, and let $Z$ be the number of empty bins. Then $\mathbb{E}[Z] = n(1 - \frac1n)^m$. The empty bins are dependent, but $Z$ is a function of the bins $\xi_1, \ldots, \xi_m$ of the balls, and moving one ball changes $Z$ by at most $1$. Part 2 with $c_k = 1$ gives
$$ \mathbb{P}(Z - \mathbb{E}[Z] \ge s) \le e^{-s^2/(2m)} . $$
The Go function `EmptyBins` throws $100$ balls into $100$ bins $100\,000$ times with seed $6$. Here $\mathbb{E}[Z] = 36.6032$, the sample mean is $36.6002$, and the sample standard deviation is $3.1221$.

| $s$ | $2$ | $4$ | $6$ | $8$ | $10$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(Z - \mathbb{E}[Z] \ge s)$, simulated | $0.26987$ | $0.10633$ | $0.02899$ | $0.00560$ | $0.00080$ |
| $e^{-s^2/200}$ | $0.9802$ | $0.9231$ | $0.8353$ | $0.7261$ | $0.6065$ |

The bound has the Gaussian form but the wrong scale: most balls do not change $Z$ when they move, and the standard deviation is $3.1$ and not $10$. @fig:mart-azuma compares the bound with a fair walk, where it is sharp on the exponential scale, and with the empty bins.

::: figure fig:mart-azuma {fig=p3-mart-azuma width=1.0 panels=2}
The Azuma-Hoeffding bound $e^{-s^2/200}$ for $n = 100$ increments bounded by $1$, on a log scale. (a) The exact tail $\mathbb{P}(S_{100} \ge s)$ of the fair walk (dots): it falls at the rate of the bound. (b) The tail of the number $Z$ of empty bins for $100$ balls in $100$ bins, from $20\,000$ throws with numpy seed $12$ (dots). The bound holds but it is far from the truth, since $Z$ has the standard deviation $3.1$.
:::

## Combinatorial uses

::: example ex:mart-chromatic (The chromatic number of a random graph)
Let $G$ be the random graph $G(n, p)$ on the vertices $1, \ldots, n$, and let $\chi(G)$ be its chromatic number. This is the least number of colours in a colouring with no edge between two vertices of the same colour. For $k = 2, \ldots, n$, let $\xi_k$ be the vector of the edges between $k$ and the vertices $1, \ldots, k - 1$. These vectors are independent, and they determine $G$. Changing the edges at one vertex $k$ changes $\chi$ by at most $1$: give $k$ a new colour of its own. Part 2 of @prop:mart-azuma with $n - 1$ coordinates and $c_k = 1$ gives
$$ \mathbb{P}\big(\lvert \chi(G) - \mathbb{E}[\chi(G)] \rvert \ge \lambda \sqrt{n - 1}\big) \le 2 e^{-\lambda^2/2} . $$
Nobody knows $\mathbb{E}[\chi(G)]$ exactly, but $\chi(G)$ is within a few multiples of $\sqrt{n}$ of it with high probability [@shamirspencer1987]. For $p = \frac12$ the mean grows like $n / (2 \log_2 n)$ [@alon2016, Chapter 7].
:::

In the same way, the length $L_n$ of a longest common subsequence of two random words of length $n$ is within $O(\sqrt n)$ of its mean with high probability (@exr:mart-azuma-lcs). The limit of $\mathbb{E}[L_n]/n$ exists [@chvatalsankoff1975], but its value is unknown.

::: check chk:mart-azuma
1. A fair walk has $\lvert S_k - S_{k-1} \rvert = 1$. What does @eq:mart-azuma give for $\mathbb{P}(S_{100} \ge 30)$?
2. In the empty bins, why does moving one ball change $Z$ by at most $1$?
3. The independence number of a graph is the largest size of a set of vertices with no edge between them. Show that it also changes by at most $1$ when the edges at one vertex change.
:::
