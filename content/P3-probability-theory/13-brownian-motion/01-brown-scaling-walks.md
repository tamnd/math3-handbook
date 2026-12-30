---
title: Random walks seen from far away
---

Let $\xi_1, \xi_2, \ldots$ be independent with $\mathbb{P}(\xi_k = 1) = \mathbb{P}(\xi_k = -1) = \frac12$, let $S_0 = 0$ and $S_k = \xi_1 + \cdots + \xi_k$. For $n \ge 1$ the rescaled walk is
$$ W_n(t) = \frac{S_{\lfloor nt \rfloor}}{\sqrt{n}} \qquad (t \ge 0) . $$ {#eq:brown-rescaled}
Time runs $n$ times faster, and space shrinks by $\sqrt{n}$. Only the factor $\sqrt{n}$ keeps the variance $\operatorname{Var} W_n(1) = 1$ fixed. A factor $n^{-a}$ with $a > \frac12$ sends $W_n(1)$ to $0$, and one with $a < \frac12$ makes its variance grow without bound.

The Go function `RescaledWalk` runs $100\,000$ walks with $n = 100$ from seed $1$. The sample variances of $W_n(0.3)$ and $W_n(0.7)$ are $0.3004$ and $0.6998$, and their sample covariance is $0.3016$. Exactly, for $j \le k$,
$$ \operatorname{Cov}(S_j, S_k) = \operatorname{Var}(S_j) + \operatorname{Cov}(S_j, S_k - S_j) = j , $$
since $S_k - S_j$ is independent of $S_j$. So $\operatorname{Cov}(S_j, S_k) = \min(j, k)$, and $\operatorname{Cov}\big(W_n(s), W_n(t)\big) = \min(s, t)$ when $ns$ and $nt$ are integers. In general it is $\min(\lfloor ns \rfloor, \lfloor nt \rfloor)/n$, which differs from $\min(s, t)$ by less than $1/n$.

## The limits of the finite-dimensional laws

For one time $t$, the central limit theorem gives $W_n(t) \Rightarrow N(0, t)$: $S_{\lfloor nt \rfloor} / \sqrt{\lfloor nt \rfloor}$ tends to $N(0, 1)$, and $\sqrt{\lfloor nt \rfloor / n} \to \sqrt{t}$. For several times we use the Cramér-Wold device of Chapter 6.

::: proposition prop:brown-walk-fdd (Finite-dimensional limits of the walk)
Let $0 \le t_1 < t_2 < \cdots < t_m$. Then
$$ \big(W_n(t_1), \ldots, W_n(t_m)\big) \Rightarrow N(0, \Sigma) , \qquad \Sigma_{ij} = \min(t_i, t_j) . $$
:::

::: proof
Let $t_0 = 0$, and let $D_n = (D_{n,1}, \ldots, D_{n,m})$ with $D_{n,i} = W_n(t_i) - W_n(t_{i-1})$. The increment $D_{n,i}$ is a sum of $m_i = \lfloor nt_i \rfloor - \lfloor nt_{i-1} \rfloor$ steps, divided by $\sqrt{n}$, and the $m$ blocks of steps are disjoint. So the $D_{n,i}$ are independent, and for $u \in \mathbb{R}^m$,
$$ \mathbb{E}\big[e^{i \langle u, D_n \rangle}\big] = \prod_{i=1}^{m} \cos\Big(\frac{u_i}{\sqrt{n}}\Big)^{m_i} . $$
As $n \to \infty$, $m_i / n \to t_i - t_{i-1}$ and $\log \cos x = -\frac{x^2}{2} + O(x^4)$. So $m_i \log \cos(u_i / \sqrt{n}) \to -\frac12 u_i^2 (t_i - t_{i-1})$, and the product tends to $\exp\big(-\frac12 \sum_i u_i^2 (t_i - t_{i-1})\big)$. This is the characteristic function of a vector $D$ of independent coordinates $D_i \sim N(0, t_i - t_{i-1})$. By part 3 of the Cramér-Wold device (@thm:chf-cramer-wold), $D_n \Rightarrow D$.

The vector $\big(W_n(t_i)\big)_i$ is $A D_n$, where $A$ is the lower triangular matrix of ones. The map $x \mapsto Ax$ is continuous, so $A D_n \Rightarrow AD$ by the mapping theorem (@thm:wconv-mapping). By part 2 of @prop:lind-gaussian-linear, $AD \sim N(0, A \Lambda A^{\mathsf T})$ with $\Lambda = \operatorname{diag}(t_i - t_{i-1})$, and
$$ (A \Lambda A^{\mathsf T})_{ij} = \sum_{k \le \min(i, j)} (t_k - t_{k-1}) = \min(t_i, t_j) . $$
:::

::: lean prop:brown-walk-fdd
:::

The proof uses only the mean $0$ and the variance $1$ of the steps, through $\log \cos x \approx -x^2/2$. With the CLT of Chapter 6 in place of this computation, the same limit holds for any steps with the mean $0$ and the variance $1$. The limit forgets the law of the steps. This universality is one reason why the limit object matters.

## Bachelier and Einstein

The limit has two independent discoveries. In 1900 Bachelier modelled the price of a bond on the Paris exchange as the limit of a fair game. He found the normal law with variance proportional to $t$ for its increments, and the formula $2\,\mathbb{P}(X_t \ge a)$ for the chance that the price reaches $a$ by the time $t$ [@bachelier1900]. In 1905 Einstein explained the motion of pollen grains in water, seen by Brown in 1827, by the impacts of molecules. He derived the heat equation for the density of a grain, so that its displacement at the time $t$ is normal with variance $2Dt$ [@einstein1905]. Perrin measured $D$ in 1908 and from it the number of Avogadro. Both men worked with laws at finitely many times. A model of a random continuous path came only with Wiener in 1923.

@prop:brown-walk-fdd fixes the laws at finitely many times. It says nothing about the path as a whole. The opening table asked about $\max_{t \le 1} W_n(t)$, which depends on all times at once. @sec:brown-paths and @sec:brown-martingales return to the maximum.

::: check chk:brown-scaling-walks
1. Find $\operatorname{Cov}\big(W_n(0.25), W_n(0.75)\big)$ for $n = 100$ and for $n = 10$.
2. Why does $\big(W_n(\frac12), W_n(1) - W_n(\frac12)\big)$ tend to a pair of independent $N(0, \frac12)$ variables?
3. Let the steps $\xi_k$ have the law $N(0, 1)$. Is the law of $\big(W_n(t_1), \ldots, W_n(t_m)\big)$ then exactly Gaussian for each $n$? Is its covariance exactly $\min(t_i, t_j)$?
:::
